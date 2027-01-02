const http=require('http'),fs=require('fs'),{spawn}=require('child_process');const {chromium}=require('playwright');const mode=process.argv[2];
const srv=http.createServer((q,r)=>{try{const f=''+__dirname+'+decodeURI(q.url.split('?')[0]);r.setHeader('content-type',f.endsWith('html')?'text/html':f.endsWith('css')?'text/css':'');r.end(fs.readFileSync(f))}catch(e){r.writeHead(404);r.end()}}).listen(0,async()=>{const u='http://localhost:'+srv.address().port+'/film.html';const b=await chromium.launch();
const mk=async h=>{const p=await b.newPage();p.on('pageerror',e=>console.log(e.message));await p.goto(u+h);await p.evaluate(()=>window.ready);return p};
const grab=(p,t)=>p.evaluate(t=>{draw(t);return c.toDataURL('image/jpeg',.94).split(',')[1]},t).then(d=>Buffer.from(d,'base64'));
if(mode==='test'){for(const[h,n]of[['','w'],['#sq','s']]){const p=await mk(h);for(const t of(process.argv[3]||'2.9,5.2,6.6,9.5,12.6,15.5,19').split(','))fs.writeFileSync(`t-${n}-${t}.jpg`,await grab(p,+t))}}
else{const h=mode==='sq'?'#sq':'',fps=24,N=Math.round(19.8*fps),K=2,ps=await Promise.all([...Array(K)].map(()=>mk(h)));const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','slow','-crf','26','-pix_fmt','yuv420p','-movflags','+faststart','-an',mode+'.mp4'],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i+=K){const fr=await Promise.all(ps.map((p,k)=>i+k<N?grab(p,(i+k)/fps):null));for(const f of fr)if(f)ff.stdin.write(f)}ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close();srv.close()})
