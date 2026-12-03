const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+__dirname+'/cards.html');await pg.waitForTimeout(400);
for(const id of ['intro','outro','frame']){await pg.evaluate(i=>show(i),id);await pg.screenshot({path:`${__dirname}/${id}.png`});}
await b.close();})();
