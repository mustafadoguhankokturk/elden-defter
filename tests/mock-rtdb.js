// Firebase RTDB REST + SSE mock, with the app's security rules emulated
const http=require('http');let tree={};const subs=[];const fs=require('fs');
const seg=p=>p.replace(/\.json$/,'').split('/').filter(Boolean);
const get=(t,s)=>{for(const k of s){if(t==null||typeof t!=='object')return null;t=t[k]}return t===undefined?null:t};
function set(s,v){let t=tree;for(let i=0;i<s.length-1;i++){if(typeof t[s[i]]!=='object'||!t[s[i]])t[s[i]]={};t=t[s[i]]}if(v===null)delete t[s[s.length-1]];else t[s[s.length-1]]=v}
const sv=(v,now)=>{if(v&&typeof v==='object'){if(v['.sv']==='timestamp')return now;for(const k in v)v[k]=sv(v[k],now)}return v};
// rules: returns true if write allowed
function canWrite(s,v,now){
  if(s[0]==='p')return s.length===2&&s[1].length===32&&get(tree,s)===null;
  if(s[0]==='d')return s.length>=2&&s[1].length===64;
  if(s[0]==='a'&&s.length===3){const aid=s[1],f=s[2],cur=get(tree,s);if(aid.length!==64)return false;
    if(['w','ilk','s1','s2','s3'].includes(f))return cur===null;
    if(f==='x')return v===true;return false}
  return false;
}
function canRead(s){return (s[0]==='p'&&s.length===2&&s[1].length===32)||(s[0]==='d'&&s.length>=2&&s[1].length===64)||(s[0]==='a'&&s.length>=2&&s[1].length===64)}
function notify(s,v){for(const x of subs){if(s.length>=x.s.length&&x.s.every((k,i)=>k===s[i]))x.r.write('event: put\ndata: '+JSON.stringify({path:'/'+s.slice(x.s.length).join('/'),data:v})+'\n\n')}}
http.createServer((q,r)=>{
  const h={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Methods':'GET,PUT,PATCH,OPTIONS','Access-Control-Allow-Headers':'content-type'};
  const u=new URL(q.url,'http://x');const s=seg(u.pathname);
  if(q.method==='OPTIONS'){r.writeHead(204,h);return r.end()}
  if(fs.existsSync('/tmp/mock_off')){r.writeHead(503,h);return r.end()}
  const deny=()=>{r.writeHead(401,{...h,'Content-Type':'application/json'});r.end('{"error":"Permission denied"}')};
  if(q.method==='GET'){if(!canRead(s))return deny();
    if((q.headers.accept||'').includes('text/event-stream')){r.writeHead(200,{...h,'Content-Type':'text/event-stream'});r.write('event: put\ndata: '+JSON.stringify({path:'/',data:get(tree,s)})+'\n\n');const sub={s,r};subs.push(sub);q.on('close',()=>subs.splice(subs.indexOf(sub),1));return}
    r.writeHead(200,{...h,'Content-Type':'application/json'});return r.end(JSON.stringify(get(tree,s)))}
  let b='';q.on('data',c=>b+=c);q.on('end',()=>{const now=Date.now();const v=sv(JSON.parse(b),now);
    if(q.method==='PUT'){if(!canWrite(s,v,now))return deny();set(s,v);notify(s,v)}
    else if(q.method==='PATCH'){for(const k in v)if(!canWrite([...s,k],v[k],now))return deny();for(const k in v){set([...s,k],v[k]);notify([...s,k],v[k])}}
    r.writeHead(200,{...h,'Content-Type':'application/json'});r.end(JSON.stringify(v))});
}).listen(8790,()=>console.log('mock on 8790'));
