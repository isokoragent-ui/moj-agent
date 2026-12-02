const {chromium}=require('playwright');const d=process.argv[2];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:1748}});
await p.goto('file://'+d+'/card.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const i of ['front','back'])await (await p.$('#'+i)).screenshot({path:`${d}/${i}.png`});await b.close()})();
