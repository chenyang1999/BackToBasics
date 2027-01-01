const { chromium } = require("playwright")
const { pathToFileURL } = require('url'), path=require('path')
const fs=require('fs'),assert=require('assert')
const table={
 '判分器':['[data-preset="30"]','#submit','#repeat'],
 '条件概率':['#givenFast','#obsLost','#reset','#givenWin'],
 '光圈实验':['#more','#showCover','#four','#draw100','#showAB','#reset']
}
;(async()=>{
 const launch=process.env.TEST_BROWSER || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
 const browser=await chromium.launch(fs.existsSync(launch)?{headless:true,executablePath:launch}:{headless:true})
 try{
 for(const [name,buttons] of Object.entries(table)){
  for(const width of [390,1280]){
   const page=await browser.newPage({viewport:{width,height:830}})
   const issues=[];page.on('pageerror',err=>issues.push(err.message));page.setDefaultTimeout(2200)
   await page.route(/https?:\/\//,r=>r.abort())
   await page.goto(pathToFileURL(path.resolve('交互式实验',name+'.html')).href)
   const shot=async id=>{if(width===390)await page.screenshot({path:'build/'+name+id+'.png'})}
   await shot(0)
   for (const id of buttons) {
    const button=page.locator(id)
    if(!await button.isVisible())await button.evaluate(e=>{let d=e.closest('details');if(d)d.open=true})
    await button.click()
    if(id==='#more')assert((await page.locator('body').innerText()).includes('5.15'))
    if(id==='#givenFast')assert((await button.getAttribute('aria-pressed'))==='true')
    if(id==='#showCover')await shot(1)
    const gap=await page.evaluate(()=>document.body.scrollWidth-innerWidth)
    if(gap>1)issues.push(id+' overflow '+gap)
   }
   console.log(width,name,issues.length?issues:'OK')
   assert.equal(issues.length,0)
   await page.close()
  }
 }
 }finally{await browser.close()}
})().catch(e=>{console.error(e.message);process.exit(1)})
