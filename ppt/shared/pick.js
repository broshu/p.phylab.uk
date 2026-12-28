// 课堂抽人：所有网页课件共用这一个文件。课件末尾只有一行引用，改这里，引用它的课件一起更新：
//   <script async src="https://p.phylab.uk/ppt/shared/pick.js"></script>
// 图标在笔的上面。点一下：名字滚动后停在一个人；再点图标、点屏幕或按任意翻页键收起。
// 抽出一人后闪出 5 个名字（从还没抽过的人里选），下一次抽时这 5 人每人的机会是别人的 10 倍；每抽一次换一批。
// 这份文件没载入（断网）时只是没有抽人图标，课件和笔不受影响。#check 和 #sheet 里不启用。
// 名单只写姓名。加一个班就在 ROSTERS 里加一行，姓名用空格隔开。
(function(){
'use strict';
var ROSTERS={
'103':'蔡昕儿 陈昊然 陈苏忆 陈一然 陈怡亲 丁一珊 韩佳怡 胡彬玥 梁衿梦 刘楚煜 刘双双 柳懿珊 陆瑶 潘晨旭 王馨语 王一诺 王雨杭 魏依依 温梵一 吴一诺 张歆依 赵怡 赵懿 郑雨霏 周以琳 包宇轩 陈奕楷 谌锦贤 方紫岳 高思淇 来宇轩 梁子涵 沈鑫 慎启道 孙皓轩 孙明宇 谭睿博 汪铭涛 汪雨辰 汪子轩 王佳俊 徐畅 徐承炫 许力川 杨程凯 于泽瀚 周品亦 周邵祺'
};
var ROUND=60*60*1000;   // 一轮从第一次抽算起，过 60 分钟当作新的一节课，重新开始
var HOT=5,TIMES=10;     // 闪出几个名字、下一次抽时的倍率
if(/^#(check|sheet=\d+)$/.test(location.hash)||document.getElementById('pick-t')||!document.getElementById('wp-stage'))return;

var ids=Object.keys(ROSTERS),mem={},cls=null,open=false,rolling=0;
function get(k){try{var v=localStorage.getItem('pick:'+k);if(v!==null)return v}catch(e){}return mem[k]===undefined?null:mem[k]}
function set(k,v){mem[k]=v;try{localStorage.setItem('pick:'+k,v)}catch(e){}}
function names(c){return ROSTERS[c].split(/\s+/).filter(Boolean)}
function choose(){ // 课件名以班级开头的（如“208 学考复习…”）直接用那个班；其余用这台电脑上次选的；只有一个班时不用选
 var t=/^\s*(\d{3})(?!\d)/.exec(document.title),c=get('class');
 return t&&ROSTERS[t[1]]?t[1]:ROSTERS[c]?c:ids.length===1?ids[0]:null}
function rest(c,d){return names(c).filter(function(n){return d.indexOf(n)<0})}
function some(a,k){a=a.slice();var o=[];while(a.length&&o.length<k)o.push(a.splice(Math.floor(Math.random()*a.length),1)[0]);return o}
function draw(c){ // 只算结果，名字停下来时才用 keep() 记下，中途收起不算抽过
 var now=Date.now(),s;try{s=JSON.parse(get('done:'+c))}catch(e){}
 if(!s||!Array.isArray(s.d)||!(now-s.t>=0&&now-s.t<ROUND))s={t:now,d:[]};
 var hot=Array.isArray(s.h)?s.h:[],left=rest(c,s.d);
 if(!left.length){left=rest(c,s.d.slice(-1));if(!left.length)left=names(c);s.d=[]}    // 全抽完了，重来；不连着抽同一个人
 var w=left.map(function(n){return hot.indexOf(n)<0?1:TIMES}),x=Math.random()*w.reduce(function(a,b){return a+b},0),i=0;
 while(i<left.length-1&&(x-=w[i])>=0)i++;
 var who=left[i],d=s.d.concat(who),next=rest(c,d);if(!next.length)next=rest(c,[who]);
 var h=some(next,HOT);
 return{who:who,hot:h,keep:function(){set('done:'+c,JSON.stringify({t:s.t,d:d,h:h}))}}}

// 放在笔的盒子 #pen-ui 里：笔开着时，点这里不会划线，也不会翻页
var ui=document.getElementById('pen-ui');
if(!ui){ui=document.createElement('div');ui.id='pen-ui';document.body.appendChild(ui)}
var css=document.createElement('style');css.textContent=
'#pen-ui{--b:clamp(46px,3.4vw,76px);position:fixed;right:14px;bottom:12px;z-index:13}'+
'#pen-ui #pick-t{display:flex!important;align-items:center;justify-content:center;position:absolute;right:0;bottom:calc(var(--b) + 16px);width:var(--b);height:var(--b);padding:0;border:0;border-radius:50%;background:rgba(20,24,32,.72);box-shadow:0 0 0 1px rgba(255,255,255,.4);cursor:pointer;opacity:.38;touch-action:manipulation}'+
'#pen-ui #pick-t.sel{opacity:1;box-shadow:0 0 0 3px #fff,0 0 0 6px #1F5FA8}'+
'#pick-t svg{width:58%;height:58%;pointer-events:none}'+
'#pick-o{position:fixed;left:0;top:0;right:0;bottom:0;display:none;align-items:center;justify-content:center;background:rgba(15,18,24,.45);cursor:pointer;z-index:-1}'+
'#pick-o.on{display:flex}'+
'#pick-c{min-width:46vw;box-sizing:border-box;padding:3.4vw 5vw 2.2vw;border-radius:2vw;background:#fff;color:#15181E;text-align:center;box-shadow:0 1vw 4vw rgba(0,0,0,.35);font-family:"PingFang SC","Microsoft YaHei","Noto Sans CJK SC","Source Han Sans SC",sans-serif}'+
'#pick-n{font-size:11vw;line-height:1.25;font-weight:700;white-space:nowrap;color:#5B6472}'+
'#pick-n.got{color:#1F5FA8;animation:pick-in .3s ease-out}'+
'@keyframes pick-in{from{transform:scale(.86)}to{transform:none}}'+
'#pick-h{visibility:hidden;margin-top:.6vw;padding-top:1.3vw;border-top:2px solid #E3E8EF}'+
'#pick-h.on{visibility:visible}'+
'#pick-h p{margin:0;font-size:max(15px,1.5vw);line-height:1.4;color:#5B6472}'+
'#pick-h div{display:flex;justify-content:center;gap:1.1vw;margin-top:.8vw}'+
'#pick-h span{padding:.5vw 1.2vw;border-radius:1vw;background:#FFE9A8;color:#7A4B00;font-size:3vw;line-height:1.35;font-weight:700;white-space:nowrap}'+
'#pick-h.on span{animation:pick-flash .9s ease-out both}'+
'@keyframes pick-flash{0%{opacity:0;transform:scale(.7)}25%{opacity:1;transform:scale(1.12);background:#FFC400}45%{opacity:.25}65%{opacity:1;background:#FFC400}100%{opacity:1;transform:none}}'+
'#pick-r{display:flex;justify-content:center;gap:1.2vw;margin-top:1.6vw}'+
'#pen-ui #pick-r button{display:inline-block!important;width:auto;height:auto;border:0;border-radius:3vw;padding:.7vw 2vw;background:#EEF2F7;box-shadow:none;color:#3A4350;font:500 max(16px,1.5vw)/1.4 "PingFang SC","Microsoft YaHei",sans-serif;cursor:pointer;touch-action:manipulation}'+
'#pick-r.ask{margin:0;gap:2vw}#pen-ui #pick-r.ask button{font-size:4vw;font-weight:700;padding:1.4vw 3.4vw;color:#1F5FA8}'+
'body.wp-sheet #pen-ui{display:none}';
document.head.appendChild(css);

function mk(t,id,p){var e=document.createElement(t);if(id)e.id=id;p.appendChild(e);return e}
var over=mk('div','pick-o',ui),card=mk('div','pick-c',over),nm=mk('div','pick-n',card),hot=mk('div','pick-h',card),row=mk('div','pick-r',card),b=mk('button','pick-t',ui);
b.type='button';b.setAttribute('aria-label','抽人回答');
b.innerHTML='<svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12.5" cy="11" r="5"/><path d="M3.5 27c0-5.4 3.8-9 9-9s9 3.6 9 9"/><path d="M22.6 7.6a3.2 3.2 0 1 1 4.6 2.9c-1 .5-1.5 1.1-1.5 2.2M25.7 16.6v.1"/></svg>';
function btn(label,f){var x=mk('button','',row);x.type='button';x.textContent=label;x.addEventListener('click',function(e){e.stopPropagation();x.blur();f()})}
function show(on){open=on;over.classList.toggle('on',on);b.classList.toggle('sel',on);if(!on){clearTimeout(rolling);rolling=0}}
function ask(){nm.style.display=hot.style.display='none';row.innerHTML='';row.className='ask';ids.forEach(function(c){btn(c+' 班',function(){cls=c;set('class',c);go()})})}
function go(){
 if(!cls)cls=choose();if(!cls){show(true);ask();return}
 var all=names(cls),pick=draw(cls),n=0,N=16,prev='';clearTimeout(rolling);
 row.className='';row.innerHTML='';row.style.visibility='hidden';btn('再抽一个',go);
 if(ids.length>1)btn(cls+' 班，换班',ask);
 nm.style.display=hot.style.display='';nm.className='';flash([]);show(true);
 (function step(){
  if(n++<N){var x;do{x=all[Math.floor(Math.random()*all.length)]}while(x===prev&&all.length>1);prev=x;nm.textContent=x;rolling=setTimeout(step,45+n*n*.65);return}
  rolling=0;pick.keep();nm.textContent=pick.who;nm.className='got';row.style.visibility='';rolling=setTimeout(function(){rolling=0;flash(pick.hot)},700)})()}
function flash(a){hot.className='';hot.innerHTML='<p>下一次抽，这几位的机会是 '+TIMES+' 倍</p><div></div>';
 (a.length?a:['　']).forEach(function(n,i){var x=mk('span','',hot.lastChild);x.textContent=n;x.style.animationDelay=i*.12+'s'});if(a.length)hot.className='on'}
function ready(){row.style.visibility=''}
b.addEventListener('click',function(e){e.stopPropagation();b.blur();if(open)show(false);else{ready();go()}});
over.addEventListener('click',function(e){e.stopPropagation();if(nm.className==='got'||nm.style.display==='none')show(false)});   // 滚动时点屏幕不算，免得手快把结果点没
// 名字显示着的时候，键盘和翻页笔的第一下只收起名字，不翻页
addEventListener('keydown',function(e){if(!open||e.ctrlKey||e.metaKey||e.altKey)return;
 if(['Escape','ArrowRight','ArrowDown','PageDown',' ','Enter','ArrowLeft','ArrowUp','PageUp','Backspace'].indexOf(e.key)<0)return;
 e.preventDefault();e.stopImmediatePropagation();if(nm.className==='got'||nm.style.display==='none')show(false)},true);
})();
