import sys,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import *
from playwright.sync_api import sync_playwright
W,H,touchm,tag=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]=='1',sys.argv[4]
def touch(cdp,typ,x,y):
    cdp.send('Input.dispatchTouchEvent',{'type':typ,'touchPoints':[] if typ=='touchEnd' else [{'x':x,'y':y,'id':1}]})
S="({x:Math.round(__T.hero.x),near:__T.near?__T.near.id:null,toast:document.getElementById('toast')&&document.getElementById('toast').classList.contains('on')?document.getElementById('toast').textContent:null,q:__T.toastQ.slice(),sessT:+__T.sessT.toFixed(1),moved:__T.moved,lemVis:+__T.lemur.vis.toFixed(2),lemJoined:__T.lemur.joined,lemX:__T.lemur.x})"
with sync_playwright() as p:
    b,ctx,pg,log=mk(p,W,H,touchm,'en-US')
    cdp=ctx.new_cdp_session(pg)
    pg.goto(URL);pg.wait_for_timeout(1300)
    print('welcome',pg.evaluate("__T.objs.slice(0,2).map(o=>[o.id,o.type,o.x,o.r])"))
    if touchm: pg.tap('#play')
    else: pg.click('#play')
    pg.wait_for_timeout(300)
    tl=[]
    for i in range(9):
        tl.append(pg.evaluate(S));pg.wait_for_timeout(1000)
    print('idle 9s',json.dumps(tl))
    wx=pg.evaluate("__T.objs[0].x")
    if touchm:
        bb=pg.locator('#pad button[data-k=right]').bounding_box();x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2
        for i in range(60):
            if pg.evaluate("__T.near&&__T.near.id===0"):break
            touch(cdp,'touchStart',x,y);pg.wait_for_timeout(60);touch(cdp,'touchEnd',x,y);pg.wait_for_timeout(40)
    else:
        for i in range(60):
            if pg.evaluate("__T.near&&__T.near.id===0"):break
            pg.keyboard.down('ArrowRight');pg.wait_for_timeout(40);pg.keyboard.up('ArrowRight');pg.wait_for_timeout(30)
    tl=[]
    for i in range(4):
        tl.append(pg.evaluate(S));
        if i==1: shot(pg,'%s-arrivee-panneau'%tag)
        pg.wait_for_timeout(700)
    print('at sign',json.dumps(tl))
    if touchm:
        bb=pg.locator('#pad button[data-k=act]').bounding_box();x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2
        touch(cdp,'touchStart',x,y);pg.wait_for_timeout(120);touch(cdp,'touchEnd',x,y)
    else: pg.keyboard.press('e')
    pg.wait_for_timeout(600)
    print('panel open',pg.evaluate("!document.getElementById('panel').hidden"),pg.evaluate("document.getElementById('ptitle')&&document.getElementById('ptitle').textContent"))
    pg.keyboard.press('Escape') if not touchm else pg.tap('#pclose')
    pg.wait_for_timeout(300)
    tl=[]
    for i in range(6):
        tl.append(pg.evaluate(S))
        if tl[-1]['toast'] and 'lem' not in locals():
            lem=1;shot(pg,'%s-bulle-apres'%tag)
        pg.wait_for_timeout(500)
    print('after close',json.dumps(tl))
    # walk toward lemur
    if touchm:
        bb=pg.locator('#pad button[data-k=right]').bounding_box();x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2
        touch(cdp,'touchStart',x,y);pg.wait_for_timeout(1300);touch(cdp,'touchEnd',x,y)
    else:
        pg.keyboard.down('ArrowRight');pg.wait_for_timeout(1300);pg.keyboard.up('ArrowRight')
    for i in range(40):
        if pg.evaluate("__T.lemur.joined"):break
        if touchm:
            touch(cdp,'touchStart',x,y);pg.wait_for_timeout(60);touch(cdp,'touchEnd',x,y);pg.wait_for_timeout(30)
        else:
            pg.keyboard.down('ArrowRight');pg.wait_for_timeout(40);pg.keyboard.up('ArrowRight')
    tl=[]
    for i in range(8):
        tl.append(pg.evaluate(S))
        if tl[-1]['toast'] and 'lem2' not in locals():
            lem2=1;shot(pg,'%s-bulle-lemurien'%tag);tl[-1]['bub']=pg.evaluate("(()=>{const r=document.getElementById('toast').getBoundingClientRect();const h=document.querySelector('.hud').getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom),'hudBottom',Math.round(h.bottom)]})()")
        pg.wait_for_timeout(400)
    print('walk',json.dumps(tl))
    print(json.dumps(log))
    b.close()
