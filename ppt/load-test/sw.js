// 只给 /ppt/load-test/ 用：把这个目录里的网页和它要的文件按慢网速放出来。测完删掉。
let C={rate:50,lat:2000,stall:0,kill:0,off:0},net=Promise.resolve(),used={};
self.addEventListener('install',e=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('message',e=>{C=Object.assign({rate:50,lat:2000,stall:0,kill:0,off:0},e.data);net=Promise.resolve();used={};e.ports[0].postMessage('ok')});
const nap=t=>new Promise(r=>setTimeout(r,t));
const real=u=>{const m=/\/load-test\/run\/(.*)$/.exec(u.pathname);return m?'/ppt/'+m[1]:u.pathname};
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(u.origin!==location.origin)return;
 if(!/\/load-test\/run\//.test(u.pathname)&&!/^\/ppt\/(assets|photos|videos)\//.test(u.pathname))return;e.respondWith(slow(real(u),u))});
async function slow(path,u){const n=used[path]=(used[path]||0)+1;if(C.off)return Response.error();
 const r=await fetch(path+(path.endsWith('/')?'?sw=1':''));const b=new Uint8Array(await r.arrayBuffer()),t=r.headers.get('content-type')||'';
 let k=1;if(/html|javascript/.test(t)){const z=await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer();k=b.length/z.byteLength}   // 按压缩后的大小算时间
 await nap(C.lat);if(C.kill&&C.kill.includes(path))return new Response('',{status:503});
 const stall=C.stall&&C.stall.includes(path)&&n<=(C.times||1);let i=0,stop=false;
 const s=new ReadableStream({async pull(c){ if(stall&&i>b.length*.3){await new Promise(()=>{})}
   if(i>=b.length){c.close();return}
   const w=2048,turn=net;let go;net=new Promise(r=>go=r);await turn;if(stop){go();return}   // 所有下载共用一条慢线
   await nap(w/C.rate);go();const e=Math.min(b.length,i+Math.round(w*k));try{c.enqueue(b.subarray(i,e))}catch(x){}i=e},cancel(){stop=true}});
 const h={'content-type':t};if(k===1)h['content-length']=String(b.length);return new Response(s,{headers:h})}
