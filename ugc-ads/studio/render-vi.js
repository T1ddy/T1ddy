// node render-vi.js -> ../samples/vi-da-ca-phe.mp4 | node render-vi.js still out.jpg
const {chromium}=require('playwright'),fs=require('fs'),os=require('os'),{spawn,execFileSync:ex}=require('child_process'),FPS=30;
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exitCode=1});await p.goto('file://'+__dirname+'/vi.html');
await p.evaluate(()=>document.fonts.ready);const D=await p.evaluate(()=>DUR);
const grab=t=>p.evaluate(t=>{draw(t);return c.toDataURL('image/jpeg',.93).slice(23)},t).then(s=>Buffer.from(s,'base64'));
if(process.argv[2]==='still'){const d=fs.mkdtempSync(os.tmpdir()+'/vi');let n=0;for(const t of [0,1.2,2.6,3.4,3.85,4.7,5.3,6.7,7.3,7.9,8.5,9.1,9.6,10.5,11.45,11.8,12.2,14])fs.writeFileSync(`${d}/${String(n++).padStart(2,0)}.jpg`,await grab(t));
 ex('ffmpeg',['-y','-v','error','-i',d+'/%02d.jpg','-vf','scale=300:-1,tile=6x3','-frames:v','1',process.argv[3]]);return b.close()}
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-r',FPS,'-c:v','mjpeg','-i','-','-i',__dirname+'/voice-vi.mp3','-i',__dirname+'/bed.wav','-filter_complex',`[1:a]apad[v];[2:a]volume=.16,afade=t=out:st=${D-1}:d=1[m];[v][m]amix=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5,atrim=0:${D}[o]`,'-map','0:v','-map','[o]','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-color_range','tv','-c:a','aac','-ar','48000','-b:a','160k','-t',D,'-movflags','+faststart',__dirname+'/../samples/vi-da-ca-phe.mp4'],{stdio:['pipe','inherit','inherit']});
for(let n=0;n<Math.round(D*FPS);n++)if(!ff.stdin.write(await grab(n/FPS)))await new Promise(r=>ff.stdin.once('drain',r));
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
