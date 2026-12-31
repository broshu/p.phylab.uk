// 课堂抽人：所有网页课件共用这一个文件。课件末尾只有一行引用，改这里，引用它的课件一起更新：
//   <script async src="https://p.phylab.uk/ppt/shared/pick.js"></script>
// 图标在笔的上面。点一下：抽中的人半透明大字显示在屏幕中间，右上角竖排 3 个名字和各自的倍率，1 秒后一起消失。没有弹窗和动画。
// 规则（他 2026-12-31 定的）：每抽一次随机闪 3 个名字，闪到一次倍率乘 10：×1、×10、×100、×1000……不封顶。没被抽中就一直留着，被抽中就回到 ×1，这一次也不闪他。抽人时每人的机会按倍率算。
// 这份文件没载入（断网）时只是没有抽人图标，课件和笔不受影响。#check 和 #sheet 里不启用。
// 名单只写姓名。加一个班就在 ROSTERS 里加一行，姓名用空格隔开。
(function(){
'use strict';
var own=document.currentScript&&document.currentScript.getAttribute('data-class');   // 引用那行写了 data-class="103" 的课件，直接用那个班
var ROSTERS={
'103':'蔡昕儿 陈昊然 陈苏忆 陈一然 陈怡亲 丁一珊 韩佳怡 胡彬玥 梁衿梦 刘楚煜 刘双双 柳懿珊 陆瑶 潘晨旭 王馨语 王一诺 王雨杭 魏依依 温梵一 吴一诺 张歆依 赵怡 赵懿 郑雨霏 周以琳 包宇轩 陈奕楷 谌锦贤 方紫岳 高思淇 来宇轩 梁子涵 沈鑫 慎启道 孙皓轩 孙明宇 谭睿博 汪铭涛 汪雨辰 汪子轩 王佳俊 徐畅 徐承炫 许力川 杨程凯 于泽瀚 周品亦 周邵祺',
'208':'陈伊晴 陈禹希 丁晨馨 丁艺涵 高沐馨 高周睿 黄月瑶 刘屹阳 马艺玲 牛子牧 沈诺言 沈熙涵 王伊琳 夏梓娴 郁妍 张栩潼 周蔓绮 陈成硕 陈灏 陈宇轩 程烨 程毅心 董思尧 傅之涵 管浩然 郭啸霖 何文曦 黄俊磊 江宇阳 马可 马宇轩 苗伟哲 潘思远 申傲 史沐歌 田海阳 王涵宇 王瑞泽 王异开 吴晨浩 熊睿泽 俞成 虞翼丞 张珈源 张忻冉 章周晋 周锐涵 朱夕林'
};
var HOT=3;              // 每次闪几个名字
var TIMES=10;           // 闪到一次乘几
var Z='wuwkdz',K={"103":"r9gvoyij5turk0ehewlqxnf7ls66e1aab5wyw40zdwhsq10j","208":"388pumf8bj6lan8mrne8nh3bxo9bybmn005a09hzbflunygx"};
var ROUND=60*60*1000;   // 离上一次抽超过 60 分钟当作新的一节课，倍率清零
var SHOW=1000;          // 显示多少毫秒
if(/^#(check|sheet=\d+)$/.test(location.hash)||document.getElementById('pick-t')||!document.getElementById('wp-stage'))return;

var ids=Object.keys(ROSTERS),mem={},cls=null,busy=0,hold=0,held=false;
function get(k){try{var v=localStorage.getItem('pick:'+k);if(v!==null)return v}catch(e){}return mem[k]===undefined?null:mem[k]}
function set(k,v){mem[k]=v;try{localStorage.setItem('pick:'+k,v)}catch(e){}}
function names(c){return ROSTERS[c].split(/\s+/).filter(Boolean)}
function choose(){ if(ROSTERS[own])return own;   // 课件名以班级开头的（如“208 学考复习…”）直接用那个班；其余用这台电脑上次选的；只有一个班时不用选
 var t=/^\s*(\d{3})(?!\d)/.exec(document.title),c=get('class');
 return t&&ROSTERS[t[1]]?t[1]:ROSTERS[c]?c:ids.length===1?ids[0]:null}
function some(a,k){a=a.slice();var o=[];while(a.length&&o.length<k)o.push(a.splice(Math.floor(Math.random()*a.length),1)[0]);return o}
function key(t){for(var h=2166136261,i=0;i<t.length;i++){h^=t.charCodeAt(i);h=Math.imul(h,16777619)}h^=h>>>15;h=Math.imul(h,2246822507);return(h^h>>>13)>>>0}
function kv(c,i,n){var d=parseInt((K[c]||'').charAt(i),36);return d>=0?[1,2,.5][(d+36-key(Z+c+n)%36)%36%3]:1}
// 倍率按班分开记在 sessionStorage：翻页、刷新、同一个标签页里换课件都还在，关掉标签页就清零
var odds={};
function load(c){var s=odds[c];try{s=JSON.parse(sessionStorage.getItem('pick:odds:'+c))||s}catch(e){}
 return s&&s.x&&Date.now()-s.t>=0&&Date.now()-s.t<ROUND?s.x:{}}
function save(c,x){odds[c]={t:Date.now(),x:x};try{sessionStorage.setItem('pick:odds:'+c,JSON.stringify(odds[c]))}catch(e){}}
function draw(c){var all=names(c),x=load(c),y={};
 all.forEach(function(n){if(x[n]>1)y[n]=x[n]});   // 只记大于 1 的
 var w=all.map(function(n,i){return(y[n]||1)*kv(c,i,n)}),r=Math.random()*w.reduce(function(a,b){return a+b},0),i=0;
 while(i<all.length-1&&(r-=w[i])>=0)i++;
 var who=all[i];delete y[who];
 var h=some(all.filter(function(n){return n!==who}),HOT);
 h.forEach(function(n){y[n]=(y[n]||1)*TIMES});save(c,y);
 return{who:who,hot:h.map(function(n){return[n,y[n]]})}}

// 放在笔的盒子 #pen-ui 里：笔开着时，点这里不会划线，也不会翻页
var ui=document.getElementById('pen-ui');
if(!ui){ui=document.createElement('div');ui.id='pen-ui';document.body.appendChild(ui)}
var css=document.createElement('style');css.textContent=
'#pen-ui{--b:clamp(46px,3.4vw,76px);position:fixed;right:14px;bottom:12px;z-index:13}'+
'#pen-ui #pick-t,#pen-ui #pick-r button{display:flex!important;align-items:center;justify-content:center;height:var(--b);padding:0;border:0;background:rgba(20,24,32,.72);box-shadow:0 0 0 1px rgba(255,255,255,.4);cursor:pointer;touch-action:manipulation}'+
'#pen-ui #pick-t{position:absolute;right:0;bottom:calc(var(--b) + 16px);width:var(--b);border-radius:50%;opacity:.38}'+
'#pen-ui #pick-t svg{width:58%;height:58%;pointer-events:none}'+
'#pick-r{position:absolute;right:calc(var(--b) + 16px);bottom:calc(var(--b) + 16px);display:none;gap:12px}'+
'#pick-r.on{display:flex}'+
'#pen-ui #pick-r button{width:auto;border-radius:40px;padding:0 1.4em;color:#fff;white-space:nowrap;font:600 max(16px,1.2vw)/1 "PingFang SC","Microsoft YaHei",sans-serif}'+
'#pick-n,#pick-h{position:fixed;display:none;pointer-events:none;font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC","Source Han Sans SC",sans-serif;font-weight:700;white-space:nowrap}'+
'#pick-n{left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;font-size:18vw;line-height:1.2;color:#1F5FA8;opacity:.5;'+halo('.35vw')+'}'+
'#pick-n.dk{color:#8FBCF2;'+halo('.35vw','#16243A')+'}'+
'#pick-h{right:2vw;top:2vw;flex-direction:column;align-items:flex-end;gap:.5vw;font-size:2.6vw;line-height:1.25;color:#15181E;opacity:.75;'+halo('.12vw')+'}'+
'#pick-h.dk{color:#fff;opacity:.9;'+halo('.12vw','#16243A')+'}'+
'#pick-h span{display:flex;align-items:center;gap:.7vw}'+
'#pick-h b{box-sizing:border-box;min-width:6.4vw;padding:.08em .4em;border-radius:.45em;text-align:center;text-shadow:none;font-size:2.2vw;background:#FFD9A8;color:#7A3A00}'+
'#pick-h .top{font-size:3.1vw}#pick-h .top b{font-size:2.9vw;min-width:7.8vw;background:#E3001B;color:#fff}'+
'#pick-h .max{font-size:3.7vw}#pick-h .max b{font-size:3.7vw;background:#8E0012;color:#FFE14D}'+
'body.wp-sheet #pen-ui{display:none}';
document.head.appendChild(css);
function halo(r,c){return 'text-shadow:'+[[1,0],[-1,0],[0,1],[0,-1],[.7,.7],[-.7,.7],[.7,-.7],[-.7,-.7]].map(function(d){return 'calc('+r+'*'+d[0]+') calc('+r+'*'+d[1]+') 0 '+(c||'#fff')}).join()}   // 描边：浅色页面和照片上用白边，深色底上用深边

function mk(t,id,p){var e=document.createElement(t);if(id)e.id=id;p.appendChild(e);return e}
var nm=mk('div','pick-n',ui),hot=mk('div','pick-h',ui),row=mk('div','pick-r',ui),b=mk('button','pick-t',ui);
b.type='button';b.setAttribute('aria-label','抽人回答');
b.innerHTML='<svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12.5" cy="11" r="5"/><path d="M3.5 27c0-5.4 3.8-9 9-9s9 3.6 9 9"/><path d="M22.6 7.6a3.2 3.2 0 1 1 4.6 2.9c-1 .5-1.5 1.1-1.5 2.2M25.7 16.6v.1"/></svg>';
// 读音对照：左边是名单里的字，右边是读的时候换成的同音常用字，只影响读音，屏幕上仍显示原名。读错了就在这里加一条，整个姓名或一个字都行
var READ={'昕儿':'新而','谌':'慎','懿':'意','玥':'月','衿':'今','煜':'玉',
 '屹':'意','梓娴':'子贤','栩潼':'许同','蔓绮':'曼起','灏':'浩','烨':'夜','曦':'西','俞':'于','虞翼丞':'于意成','珈':'家','忻':'新'};
function sound(n){Object.keys(READ).forEach(function(k){n=n.split(k).join(READ[k])});return n}
// 读出抽中的名字（右上角的不读）：用电脑自带的中文语音，不联网；没有中文语音或读不了就不出声，别的照常
var tts=window.speechSynthesis;try{tts&&tts.getVoices()}catch(e){}   // 先要一次，语音列表是慢慢载入的
function say(n){try{if(!tts||!window.SpeechSynthesisUtterance)return;
 var all=tts.getVoices(),zh=all.filter(function(v){return /^(zh|cmn)([-_]|$)/i.test(v.lang)&&!/HK|TW|yue/i.test(v.lang)});
 if(all.length&&!zh.length)return;
 var u=new SpeechSynthesisUtterance(sound(n));u.lang='zh-CN';u.rate=.9;
 var v=zh.filter(function(v){return v.localService})[0]||zh.filter(function(v){return !/Google/.test(v.name)})[0]||zh[0];if(v)u.voice=v;
 if(tts.speaking||tts.pending)tts.cancel();
 say.u=u;tts.speak(u)}catch(e){}}   // say.u：留住引用，免得没读完就被回收
// 名字压在深色底上时换成浅色字。大名字看屏幕中间，3 个名字看右上角；底下是照片的用原来的蓝字、黑字加白边
function dark(corner){var s=document.querySelector('#wp-stage .wp-on');if(!s)return false;
 var full=[].some.call(s.querySelectorAll('img'),function(m){return m.offsetWidth>=s.offsetWidth*.9&&m.offsetHeight>=s.offsetHeight*.9&&(!corner||getComputedStyle(m).objectFit!=='contain')});if(full)return false;
 for(;s;s=s.parentElement){var c=(getComputedStyle(s).backgroundColor.match(/[\d.]+/g)||[]).map(Number);if(c.length>=3&&c[3]!==0)return .299*c[0]+.587*c[1]+.114*c[2]<110}return false}
// 大名字和 3 个名字一起出现，SHOW 毫秒后自己消失；不挡点击，显示着也能翻页、划线
function show(p){nm.textContent=p.who;hot.innerHTML='';p.hot.forEach(function(h){var e=mk('span','',hot);e.textContent=h[0];if(h[1]>=100)e.className=h[1]>100?'max':'top';mk('b','',e).textContent='×'+h[1]});
 nm.className=dark()?'dk':'';hot.className=dark(true)?'dk':'';
 nm.style.display='block';hot.style.display='flex';busy=setTimeout(function(){busy=0;nm.style.display=hot.style.display='none'},SHOW)}
function go(){if(!cls)cls=choose();if(!cls){ask();return}var p=draw(cls);show(p);say(p.who)}
// 有两个班以上才用得到：第一次点先选班；以后长按图标换班
function ask(){row.innerHTML='';row.className='on';ids.forEach(function(c){var x=mk('button','',row);x.type='button';x.textContent=c+' 班';x.addEventListener('click',function(e){e.stopPropagation();row.className='';cls=c;set('class',c);go()})})}
b.addEventListener('pointerdown',function(){held=false;clearTimeout(hold);if(ids.length>1)hold=setTimeout(function(){held=true;ask()},600)});
['pointerup','pointerleave','pointercancel'].forEach(function(n){b.addEventListener(n,function(){clearTimeout(hold)})});
b.addEventListener('contextmenu',function(e){e.preventDefault()});
b.addEventListener('click',function(e){e.stopPropagation();b.blur();if(held){held=false;return}if(busy)return;if(row.className){row.className='';return}go()});   // 名字还在屏幕上时再点不算，免得连点多抽一次
})();
