import sys,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import *
from playwright.sync_api import sync_playwright
MODE=sys.argv[1]
W,H=(390,844) if MODE=='port' else (844,390)
TAG='portrait' if MODE=='port' else 'paysage'
R={}
SAVE=json.dumps({"f":[0,2,3,4,5,6,7,8,10,17,18,19,20,21,22,23,25,27,28,29,30],"c":[],"b":[],"cm":0,"sq":0,"x":7000,"d":False,"so":False,"a":["explorer"],"pt":100,"ft":0,"lm":False,"lp":["en"]})
TOOLS="""(()=>[...document.querySelectorAll('header .btn')].map(b=>{const c=b.getBoundingClientRect();const s=getComputedStyle(b);if(s.display==='none'||b.hidden)return (b.id||b.textContent.trim())+':hidden';const tb=document.querySelector('header').getBoundingClientRect();return (b.id||b.textContent.trim())+':'+(c.left>=-1&&c.right<=innerWidth+1&&c.top>=-1&&c.bottom<=Math.max(tb.bottom,0)+1?'ok':'CUT')+'@'+Math.round(c.left)+','+Math.round(c.top)+' '+Math.round(c.width)+'x'+Math.round(c.height)}))()"""
def touch(cdp,typ,x,y):
    cdp.send('Input.dispatchTouchEvent',{'type':typ,'touchPoints':[] if typ=='touchEnd' else [{'x':x,'y':y,'id':1}]})
def center(pg,sel):
    bb=pg.locator(sel).bounding_box();return bb['x']+bb['width']/2,bb['y']+bb['height']/2
def hold(pg,cdp,sel,ms,check=None):
    x,y=center(pg,sel);touch(cdp,'touchStart',x,y);pg.wait_for_timeout(ms//2)
    r=pg.evaluate(check) if check else None
    pg.wait_for_timeout(ms-ms//2);touch(cdp,'touchEnd',x,y);return r
def tap(pg,cdp,sel):
    x,y=center(pg,sel);touch(cdp,'touchStart',x,y);pg.wait_for_timeout(60);touch(cdp,'touchEnd',x,y);pg.wait_for_timeout(60)
def vis(pg,sel):
    return pg.evaluate("(s)=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return {top:Math.round(r.top),bottom:Math.round(r.bottom),left:Math.round(r.left),right:Math.round(r.right),vw:innerWidth,vh:innerHeight,inview:r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth}}",sel)
with sync_playwright() as p:
    b,ctx,pg,log=mk(p,W,H,True,'en-US')
    cdp=ctx.new_cdp_session(pg)
    pg.goto(URL);pg.wait_for_timeout(1300)
    R['tools_en']=pg.evaluate(TOOLS)
    R['header_h']=pg.evaluate("Math.round(document.querySelector('header').getBoundingClientRect().height)")
    R['intro_card']=vis(pg,'#intro .card')
    R['rot']=pg.evaluate("[getComputedStyle(document.querySelector('.rot')).display,getComputedStyle(document.getElementById('landBtn')).display,getComputedStyle(document.getElementById('pad')).display]")
    shot(pg,'mobile-01-intro-portrait' if MODE=='port' else 'mobile-06-intro-paysage')
    pg.click('#langBtn');pg.wait_for_timeout(400)
    R['tools_fr']=pg.evaluate(TOOLS)
    pg.click('#langBtn');pg.wait_for_timeout(400)
    tap(pg,cdp,'#play');pg.wait_for_timeout(1500)
    R['started']=pg.evaluate("[document.getElementById('intro').hidden||getComputedStyle(document.getElementById('intro')).display,Math.round(scrollY)]")
    R['stage']=vis(pg,'#stage');R['pad']=vis(pg,'#pad')
    R['padbtns']=pg.evaluate("[...document.querySelectorAll('#pad button')].map(b=>{const r=b.getBoundingClientRect();return b.dataset.k+':'+Math.round(r.left)+','+Math.round(r.top)+' '+Math.round(r.width)+'x'+Math.round(r.height)})")
    x0=pg.evaluate("__T.hero.x")
    x,y=center(pg,'#pad button[data-k=right]');touch(cdp,'touchStart',x,y);pg.wait_for_timeout(700)
    R['pad_dn']=pg.evaluate("[document.querySelector('#pad button[data-k=right]').className,getComputedStyle(document.querySelector('#pad button[data-k=right]')).transform,getComputedStyle(document.querySelector('#pad button[data-k=right]')).backgroundColor,getComputedStyle(document.querySelector('#pad button[data-k=left]')).backgroundColor]")
    shot(pg,'mobile-03-pad-marche-portrait' if MODE=='port' else 'mobile-07-jeu-paysage')
    touch(cdp,'touchEnd',x,y);pg.wait_for_timeout(100)
    R['pad_up']=pg.evaluate("document.querySelector('#pad button[data-k=right]').className")
    R['walked']=pg.evaluate("__T.hero.x")-x0
    hold(pg,cdp,'#pad button[data-k=jump]',300);pg.wait_for_timeout(50)
    for i in range(40):
        hx=pg.evaluate("[__T.hero.x,__T.near?__T.near.id:null]")
        if hx[1]==0:break
        hold(pg,cdp,'#pad button[data-k='+('right' if hx[0]<330 else 'left')+']',60);pg.wait_for_timeout(60)
    pg.wait_for_timeout(300)
    hold(pg,cdp,'#pad button[data-k=act]',120);pg.wait_for_timeout(600)
    R['E_touch_120ms_opens']=pg.evaluate("!document.getElementById('panel').hidden")
    if not R['E_touch_120ms_opens']: pg.tap('#pad button[data-k=act]');pg.wait_for_timeout(600)
    R['panel']=pg.evaluate("!document.getElementById('panel').hidden")
    R['panel_card']=vis(pg,'#panel .card');R['pclose']=vis(pg,'#pclose')
    R['panel_more']=pg.evaluate("[...document.querySelectorAll('#pbody button')].map(b=>b.textContent.trim()).filter(t=>/more|plus/i.test(t))")
    R['panel_scroll']=pg.evaluate("(()=>{const c=document.querySelector('#panel .card');return [c.scrollHeight,c.clientHeight]})()")
    shot(pg,'mobile-04-panneau-portrait' if MODE=='port' else 'mobile-08-panneau-paysage')
    0 and print('DBG',json.dumps({k:R[k] for k in R},ensure_ascii=False),pg.evaluate('[__T.hero.x,__T.hero.y,__T.near?__T.near.id:null]'),flush=True)
    if R['panel']: tap(pg,cdp,'#pclose');pg.wait_for_timeout(400)
    R['panel_closed']=pg.evaluate("document.getElementById('panel').hidden")
    ctx.add_init_script("if(!sessionStorage.getItem('seed')){sessionStorage.setItem('seed','1');localStorage.setItem('haritiana-portfolio-v1',"+json.dumps(SAVE)+");}")
    pg.reload();pg.wait_for_timeout(1300)
    R['reload_lbl']=pg.evaluate("document.getElementById('playLbl').textContent")
    tap(pg,cdp,'#play');pg.wait_for_timeout(1200)
    for i in range(80):
        hx=pg.evaluate("[__T.hero.x,__T.near?__T.near.id:null]")
        if hx[1]==32:break
        hold(pg,cdp,'#pad button[data-k=right]',90);pg.wait_for_timeout(30)
    hold(pg,cdp,'#pad button[data-k=act]',400);pg.wait_for_timeout(600)
    R['mail_open']=pg.evaluate("!document.getElementById('panel').hidden")
    R['mail_state']=pg.evaluate("[__T.hero.x,__T.near?__T.near.id:null,__T.paused,__T.found.size,document.getElementById('playLbl').textContent,document.getElementById('intro').hidden]")
    tap(pg,cdp,'#pclose');pg.wait_for_timeout(900)
    R['end']=pg.evaluate("""(()=>{const e=document.getElementById('end');const r=e.getBoundingClientRect();const bd=e.querySelector('.badge').getBoundingClientRect();const bt=[...e.querySelectorAll('.btn')].map(b=>{const c=b.getBoundingClientRect();return b.textContent+':'+(c.top>=0&&c.bottom<=innerHeight?'in':'OUT')});const nm=[...e.querySelectorAll('.nums > *')].map(n=>{const c=n.getBoundingClientRect();return n.innerText.split(String.fromCharCode(10)).join(' ')+':'+Math.round(c.left)+'-'+Math.round(c.right)+(c.left>=r.left&&c.right<=r.right&&c.right<=innerWidth?' ok':' CUT')});return {nums:nm,open:e.open,top:Math.round(r.top),bottom:Math.round(r.bottom),vh:innerHeight,vw:innerWidth,left:Math.round(r.left),right:Math.round(r.right),badgeTop:Math.round(bd.top),esh:e.scrollHeight,ech:e.clientHeight,scrollTop:e.scrollTop,focus:document.activeElement.textContent.slice(0,30),btns:bt}})()""")
    shot(pg,'mobile-10-fin-portrait' if MODE=='port' else 'mobile-11-fin-paysage')
    touch(cdp,'touchStart',4,H-4);pg.wait_for_timeout(50);touch(cdp,'touchEnd',4,H-4);pg.wait_for_timeout(400)
    R['end_tap_outside']=pg.evaluate("[document.getElementById('end').open,document.activeElement.tagName+'#'+document.activeElement.id]")
    pg.evaluate("__T.showEnd()");pg.wait_for_timeout(400)
    pg.locator('#endRestart').scroll_into_view_if_needed();tap(pg,cdp,'#endRestart');pg.wait_for_timeout(600)
    R['end_restart']=pg.evaluate("[document.getElementById('end').open,__T.found.size,document.getElementById('xptxt').textContent,document.activeElement.tagName+'#'+document.activeElement.id]")
    pg.evaluate("scrollTo(0,0)");pg.wait_for_timeout(300)
    pg.locator('header a[href="#classique"]').click();pg.wait_for_timeout(1500)
    R['cl']=pg.evaluate("(()=>{const n=document.querySelector('.cnav');const nr=n.getBoundingClientRect();return {nav:[...n.querySelectorAll('a')].map(a=>{const c=a.getBoundingClientRect();return a.textContent+(a.classList.contains('on')?'*':'')+':'+(c.left>=Math.max(0,nr.left)-1&&c.right<=Math.min(innerWidth,nr.right)+1?'ok':'CUT')+'@'+Math.round(c.left)+'-'+Math.round(c.right)+'/'+Math.round(c.top)}),navScroll:[n.scrollWidth,n.clientWidth,getComputedStyle(n).overflowX,getComputedStyle(n).flexWrap,getComputedStyle(n).position,Math.round(nr.top),Math.round(nr.height)],mask:getComputedStyle(n).maskImage||getComputedStyle(n).webkitMaskImage}})()")
    R['pad_over_classic']=pg.evaluate("(()=>{const p=document.getElementById('pad');const r=p.getBoundingClientRect();const s=getComputedStyle(p);return {disp:s.display,vis:s.visibility,op:s.opacity,pos:s.position,top:Math.round(r.top),bottom:Math.round(r.bottom),inview:r.bottom>0&&r.top<innerHeight&&s.display!=='none'&&s.visibility!=='hidden'&&+s.opacity>0}})()")
    R['landBtn_over_classic']=pg.evaluate("(()=>{const p=document.getElementById('landBtn');const r=p.getBoundingClientRect();const s=getComputedStyle(p);return [s.display,s.position,Math.round(r.top),Math.round(r.bottom)]})()")
    R['overflow']=pg.evaluate("document.documentElement.scrollWidth-innerWidth")
    pg.wait_for_timeout(10);shot(pg,'mobile-05-classique-en-portrait' if MODE=='port' else 'mobile-09-classique-paysage')
    pg.mouse.wheel(0,1400);pg.wait_for_timeout(900)
    R['cl_scrolled']=pg.evaluate("[...document.querySelectorAll('.cnav a')].map(a=>a.textContent+(a.classList.contains('on')?'*':'')).join('|')")
    R['nav_sticky_after']=pg.evaluate("Math.round(document.querySelector('.cnav').getBoundingClientRect().top)")
    R['pad_over_classic2']=pg.evaluate("(()=>{const p=document.getElementById('pad');const r=p.getBoundingClientRect();const s=getComputedStyle(p);return [s.display,Math.round(r.top),Math.round(r.bottom)]})()")
    R['log']=log
    print(json.dumps(R,ensure_ascii=False,indent=1))
    b.close()
