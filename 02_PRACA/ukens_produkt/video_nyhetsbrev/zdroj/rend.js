const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+__dirname+'/intro.html');await pg.waitForTimeout(500);
const N=+process.argv[2]||90;const out=__dirname+'/fr';require('fs').mkdirSync(out,{recursive:true});
for(let i=0;i<N;i++){await pg.evaluate(t=>render(t),i/30);await pg.screenshot({path:`${out}/${String(i).padStart(3,'0')}.png`});}
await b.close();})();
