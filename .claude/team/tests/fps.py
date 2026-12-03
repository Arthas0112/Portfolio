import sys,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import *
from playwright.sync_api import sync_playwright
FPS="""()=>new Promise(res=>{let n=0,worst=0,last=performance.now();const t0=last;function f(t){n++;worst=Math.max(worst,t-last);last=t;if(t-t0<3000)requestAnimationFrame(f);else res({fps:Math.round(n*1000/(t-t0)),worst:Math.round(worst)})}requestAnimationFrame(f)})"""
with sync_playwright() as p:
  for w,h in [(390,844),(844,390)]:
    b,ctx,pg,log=mk(p,w,h,True,'en-US',hook=False)
    pg.goto(URL);pg.wait_for_timeout(1200);pg.tap('#play');pg.wait_for_timeout(1000)
    bb=pg.locator('#pad button[data-k=right]').bounding_box()
    pg.mouse.move(bb['x']+20,bb['y']+20);pg.mouse.down()
    r=pg.evaluate(FPS);pg.mouse.up()
    nav=pg.evaluate("(()=>{const t=performance.getEntriesByType('navigation')[0];const fcp=performance.getEntriesByName('first-contentful-paint')[0];return {fcp:fcp&&Math.round(fcp.startTime),dcl:Math.round(t.domContentLoadedEventEnd),load:Math.round(t.loadEventEnd),res:performance.getEntriesByType('resource').length,kb:Math.round(performance.getEntriesByType('resource').reduce((a,e)=>a+(e.encodedBodySize||0),0)/1024),html:Math.round(t.encodedBodySize/1024)}})()")
    print(w,h,r,nav)
    b.close()
  b,ctx,pg,log=mk(p,1280,720,False,'en-US',hook=False)
  pg.goto(URL);pg.wait_for_timeout(2000)
  print(1280,pg.evaluate("(()=>{const t=performance.getEntriesByType('navigation')[0];const fcp=performance.getEntriesByName('first-contentful-paint')[0];return {fcp:fcp&&Math.round(fcp.startTime),dcl:Math.round(t.domContentLoadedEventEnd),load:Math.round(t.loadEventEnd),res:performance.getEntriesByType('resource').length,kb:Math.round(performance.getEntriesByType('resource').reduce((a,e)=>a+(e.encodedBodySize||0),0)/1024),html:Math.round(t.encodedBodySize/1024)}})()"))
  b.close()
