import sys,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import *
from playwright.sync_api import sync_playwright
def touch(cdp,typ,x,y):
    cdp.send('Input.dispatchTouchEvent',{'type':typ,'touchPoints':[] if typ=='touchEnd' else [{'x':x,'y':y,'id':1}]})
S="""(()=>{const m=document.getElementById('optMenu');const r=m.getBoundingClientRect();return {open:m.classList.contains('open'),exp:document.getElementById('optBtn').getAttribute('aria-expanded'),focus:document.activeElement.id||document.activeElement.tagName,box:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)],items:[...m.querySelectorAll('button')].map(b=>{const c=b.getBoundingClientRect();return b.id+':'+(b.hidden||getComputedStyle(b).display==='none'?'hidden':b.textContent+'|'+b.getAttribute('aria-label')+'|'+b.getAttribute('aria-pressed')+'@'+Math.round(c.top)+'-'+Math.round(c.bottom)+(c.bottom<=innerHeight&&c.right<=innerWidth&&c.left>=0?'':' OUT'))})}})()"""
R={}
with sync_playwright() as p:
    for (W,H,tm,tag) in [(1280,720,False,'desktop'),(844,390,True,'land'),(390,844,True,'port')]:
        b,ctx,pg,log=mk(p,W,H,tm,'en-US')
        cdp=ctx.new_cdp_session(pg)
        pg.goto(URL);pg.wait_for_timeout(1300)
        r={}
        r['btn']=pg.evaluate("(()=>{const b=document.getElementById('optBtn');const s=getComputedStyle(b);return [s.display,b.textContent,b.getAttribute('aria-label'),getComputedStyle(b,'::after').content]})()")
        r['closed']=pg.evaluate(S)
        if tag=='port':
            R[tag]=r;r['log']=log;b.close();continue
        if not tm:
            pg.focus('#langBtn');pg.keyboard.press('Tab');r['tabTo']=pg.evaluate("document.activeElement.id")
            pg.keyboard.press('Enter');pg.wait_for_timeout(200);r['enter']=pg.evaluate(S)
            pg.keyboard.press('ArrowDown');r['down1']=pg.evaluate("document.activeElement.id")
            pg.keyboard.press('ArrowDown');r['down2']=pg.evaluate("document.activeElement.id")
            pg.keyboard.press('ArrowDown');r['down3']=pg.evaluate("document.activeElement.id")
            pg.keyboard.press('ArrowUp');r['up']=pg.evaluate("document.activeElement.id")
            shot(pg,'desktop-10-menu-options')
            pg.keyboard.press('Escape');pg.wait_for_timeout(150);r['esc']=pg.evaluate(S)
            pg.keyboard.press('ArrowDown');pg.wait_for_timeout(150);r['arrowOpen']=pg.evaluate(S)
            pg.keyboard.press('Enter');pg.wait_for_timeout(150);r['enterOnSnd']=pg.evaluate(S)
            pg.keyboard.press('Enter');pg.wait_for_timeout(150)
            pg.keyboard.press('Tab');pg.keyboard.press('Tab');pg.keyboard.press('Tab');pg.wait_for_timeout(150);r['tabOut']=pg.evaluate(S)
            pg.mouse.click(pg.locator('#optBtn').bounding_box()['x']+20,pg.locator('#optBtn').bounding_box()['y']+20);pg.wait_for_timeout(200);r['mouseOpen']=pg.evaluate(S)
            pg.mouse.click(600,400);pg.wait_for_timeout(200);r['clickOut']=pg.evaluate(S)
            pg.click('#play');pg.wait_for_timeout(1200)
            pg.click('#optBtn');pg.wait_for_timeout(200)
            pg.click('#charTop');pg.wait_for_timeout(300);r['char']=[pg.evaluate("document.getElementById('sheet').open"),pg.evaluate(S)['open']]
            pg.keyboard.press('Escape');pg.wait_for_timeout(300);r['charEsc']=[pg.evaluate("document.getElementById('sheet').open"),pg.evaluate("document.activeElement.id")]
            pg.click('#optBtn');pg.wait_for_timeout(200);y0=pg.evaluate("__T.hero.y")
            pg.focus('#snd');pg.keyboard.press('Space');pg.wait_for_timeout(120);r['spaceOnSnd']=[pg.evaluate("document.getElementById('snd').textContent"),'heroY',y0,pg.evaluate("__T.hero.y")]
            x0=pg.evaluate("__T.hero.x");pg.keyboard.press('ArrowDown');pg.wait_for_timeout(100);r['arrowNoWalk']=[x0,pg.evaluate("__T.hero.x")]
            pg.keyboard.press('Escape')
        else:
            x,y=[v for v in (pg.locator('#optBtn').bounding_box(),)][0]['x']+30,pg.locator('#optBtn').bounding_box()['y']+20
            touch(cdp,'touchStart',x,y);pg.wait_for_timeout(100);touch(cdp,'touchEnd',x,y);pg.wait_for_timeout(300)
            r['tapOpen']=pg.evaluate(S)
            shot(pg,'mobile-12-menu-options-paysage')
            bb=pg.locator('#mus').bounding_box()
            touch(cdp,'touchStart',bb['x']+20,bb['y']+20);pg.wait_for_timeout(100);touch(cdp,'touchEnd',bb['x']+20,bb['y']+20);pg.wait_for_timeout(300)
            r['tapMus']=[pg.evaluate("document.getElementById('mus').textContent"),pg.evaluate(S)['open']]
            r['outsideEl']=pg.evaluate("(()=>{const e=document.elementFromPoint(60,150);return e.tagName+'#'+e.id+'.'+e.className})()");touch(cdp,'touchStart',60,150);pg.wait_for_timeout(100);touch(cdp,'touchEnd',60,150);pg.wait_for_timeout(300)
            r['tapOut']=pg.evaluate(S)
            r['introStill']=pg.evaluate("!document.getElementById('intro').hidden")
            pg.tap('#play');pg.wait_for_timeout(1200)
            touch(cdp,'touchStart',x,y);pg.wait_for_timeout(100);touch(cdp,'touchEnd',x,y);pg.wait_for_timeout(300)
            r['inGameOpen']=pg.evaluate(S)
            bb=pg.locator('#pad button[data-k=right]').bounding_box()
            touch(cdp,'touchStart',bb['x']+20,bb['y']+20);pg.wait_for_timeout(100);touch(cdp,'touchEnd',bb['x']+20,bb['y']+20);pg.wait_for_timeout(300)
            r['padTapCloses']=pg.evaluate(S)['open']
        r['log']=log;R[tag]=r;b.close()
print(json.dumps(R,ensure_ascii=False,indent=0))
