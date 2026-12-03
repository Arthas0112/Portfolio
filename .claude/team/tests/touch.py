import sys,json,re
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import common
from common import *
from playwright.sync_api import sync_playwright
def touch(cdp,typ,x,y):
    cdp.send('Input.dispatchTouchEvent',{'type':typ,'touchPoints':[] if typ=='touchEnd' else [{'x':x,'y':y,'id':1}]})
def run(p,base,W,H,MS):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,locale='en-US')
    pg=ctx.new_page()
    pg.route(re.compile(r'^'+base+r'(index\.html)?(\?.*)?$'),common.inject)
    cdp=ctx.new_cdp_session(pg)
    pg.goto(base);pg.wait_for_timeout(1300)
    pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(1300)
    pg.tap('#play');pg.wait_for_timeout(1500)
    bb=pg.locator('#pad button[data-k=right]').bounding_box();x,y=bb['x']+30,bb['y']+30
    touch(cdp,'touchStart',x,y);pg.wait_for_timeout(900);touch(cdp,'touchEnd',x,y);pg.wait_for_timeout(500)
    pg.evaluate("window.__ev=[];document.addEventListener('click',e=>__ev.push('click:'+(e.target.id||e.target.className)),true);new MutationObserver(()=>__ev.push('panel hidden='+document.getElementById('panel').hidden)).observe(document.getElementById('panel'),{attributes:true})")
    near=pg.evaluate('__T.near?__T.near.id:null')
    bb=pg.locator('#pad button[data-k=act]').bounding_box();x,y=bb['x']+30,bb['y']+30
    touch(cdp,'touchStart',x,y);pg.wait_for_timeout(MS);touch(cdp,'touchEnd',x,y);pg.wait_for_timeout(1500)
    print(W,H,MS,'near',near,'open after tap:',pg.evaluate("!document.getElementById('panel').hidden"),pg.evaluate('__ev'),pg.evaluate("getComputedStyle(document.getElementById('panel')).position"))
    if pg.evaluate("!document.getElementById('panel').hidden"):
        touch(cdp,'touchStart',5,H/2);pg.wait_for_timeout(80);touch(cdp,'touchEnd',5,H/2);pg.wait_for_timeout(400)
        print('   tap outside closes:',pg.evaluate("document.getElementById('panel').hidden"))
    b.close()
with sync_playwright() as p:
    for base in [URL]:
        [run(p,base,w,h,ms) for (w,h) in [(390,844),(844,390)] for ms in (120,400,40,900)]
