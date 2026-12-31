const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
await Promise.all([['bad','badepakken'],['kjok','kjokkenpakken']].flatMap(([p,n])=>[['square','nett',1080,1080],['a4','butikk',1240,1754]].map(async([f,v,w,h])=>{
const g=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});await g.goto('file://'+__dirname+`/pakke.html?p=${p}&f=${f}&v=${v}`,{waitUntil:'networkidle'});await g.evaluate(()=>document.fonts.ready);
console.log(n,f,await g.evaluate(()=>document.fonts.check('700 20px Khand')));
const o=`${__dirname}/../../${n}_hele_aret_${v}`;await g.screenshot({path:o+(f=='a4'?'_a4':'')+'.png'});
if(f=='a4')await g.pdf({path:o+'_a4.pdf',width:'210mm',height:'297mm',printBackground:true,scale:793.7/w,pageRanges:'1'});})));await b.close()})()
