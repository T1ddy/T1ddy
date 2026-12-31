// node render.js            -> renders every hook in pack.json to ../samples
// node render.js still      -> one contact sheet to look at first
const {chromium}=require('playwright'),fs=require('fs'),{spawn,execFileSync:ex}=require('child_process');
const pack=JSON.parse(fs.readFileSync(__dirname+'/pack.json')),FPS=30,out=__dirname+'/../samples';
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.error(e));await p.goto('file://'+__dirname+'/ad.html');
await p.evaluate(async k=>{pack=k;await document.fonts.ready},pack);
const grab=(i,t)=>p.evaluate(([i,t])=>{draw(i,t);return c.toDataURL('image/jpeg',.93).slice(23)},[i,t]).then(s=>Buffer.from(s,'base64'));
if(process.argv[2]==='still'){fs.mkdirSync('/tmp/st',{recursive:true});let n=0;
 for(let i=0;i<5;i++)for(const t of [.1,2.4])fs.writeFileSync(`/tmp/st/${String(n++).padStart(2,0)}.jpg`,await grab(i,t));
 for(const t of [5,7.6,9,11.5,13.2,14.5])fs.writeFileSync(`/tmp/st/${String(n++).padStart(2,0)}.jpg`,await grab(0,t));
 ex('ffmpeg',['-y','-v','error','-i','/tmp/st/%02d.jpg','-vf','scale=270:-1,tile=8x2',process.argv[3]]);return b.close()}
for(let i=0;i<pack.hooks.length;i++){const h=pack.hooks[i],d=await p.evaluate(i=>dur(i),i),f=`${out}/${h.id}.mp4`;
 const fc=`[1:a]asplit[a][b];[a]atrim=${h.t[0]}:${h.t[1]},asetpts=PTS-STARTPTS[h];[b]atrim=${pack.body[0]}:${pack.body[1]},asetpts=PTS-STARTPTS[k];[h][k]concat=n=2:v=0:a=1,apad[v];[2:a]volume=.16[m];[v][m]amix=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5,atrim=0:${d}[o]`;
 const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-r',FPS,'-c:v','mjpeg','-i','-','-i',__dirname+'/'+pack.voice,'-i',__dirname+'/bed.wav','-filter_complex',fc,'-map','0:v','-map','[o]','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-color_range','tv','-c:a','aac','-ar','48000','-b:a','160k','-t',d,'-movflags','+faststart',f],{stdio:['pipe','inherit','inherit']});
 for(let n=0;n<Math.round(d*FPS);n++){if(!ff.stdin.write(await grab(i,n/FPS)))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log(h.id,d.toFixed(2))}
await b.close()})();
