import sys,json
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from common import *
from playwright.sync_api import sync_playwright
R={}
FPS="""()=>new Promise(res=>{let n=0,worst=0,last=performance.now();const t0=last;function f(t){n++;worst=Math.max(worst,t-last);last=t;if(t-t0<3000)requestAnimationFrame(f);else res({fps:Math.round(n*1000/(t-t0)),worst:Math.round(worst)})}requestAnimationFrame(f)})"""
def st(pg,e): return pg.evaluate(e)
def hx(pg): return st(pg,"[__T.hero.x,__T.hero.y,__T.near?__T.near.id:null]")
def walk_to(pg,x,tol=10,maxt=25):
    t0=time.time()
    while time.time()-t0<maxt:
        cx=hx(pg)[0]
        if abs(cx-x)<=tol: return True
        k='ArrowRight' if x>cx else 'ArrowLeft'
        pg.keyboard.down(k);pg.wait_for_timeout(40 if abs(cx-x)>60 else 15);pg.keyboard.up(k)
    return False
def reach(pg,o):
    if o['high']:
        for a in range(8):
            walk_to(pg,o['x']-[150,190,120,220,170,100,250,140][a])
            pg.wait_for_timeout(150)
            pg.keyboard.down('ArrowRight');pg.wait_for_timeout(60);pg.keyboard.down('Space');pg.wait_for_timeout(350);pg.keyboard.up('Space')
            t0=time.time()
            while time.time()-t0<2:
                h=hx(pg)
                if h[0]>=o['x']-15:break
                pg.wait_for_timeout(15)
            pg.keyboard.up('ArrowRight');pg.wait_for_timeout(500)
            h=hx(pg)
            if h[2]==o['id']:return True
        return False
    walk_to(pg,o['x'],tol=8);pg.wait_for_timeout(250)
    for a in range(5):
        if hx(pg)[2]==o['id']:return True
        walk_to(pg,o['x'],tol=4);pg.wait_for_timeout(250)
    return hx(pg)[2]==o['id']
with sync_playwright() as p:
    b,ctx,pg,log=mk(p,1280,720,False,'en-US')
    pg.goto(URL);pg.wait_for_timeout(1200)
    R['lang0']=st(pg,"document.documentElement.lang")
    R['landmarks']=st(pg,"({h1:[...document.querySelectorAll('h1')].map(h=>h.textContent),main:document.querySelectorAll('main').length,header:document.querySelectorAll('header').length,skip:document.querySelector('.skip').textContent,skipHref:document.querySelector('.skip').getAttribute('href')})")
    R['introText']=st(pg,"document.querySelector('[data-t=introText]').textContent")
    R['loadtxt']=st(pg,"document.getElementById('loadtxt').textContent")
    shot(pg,'desktop-01-intro')
    pg.keyboard.press('Tab');pg.wait_for_timeout(200)
    R['tab1']=st(pg,"(()=>{const a=document.activeElement;const r=a.getBoundingClientRect();return [a.className,a.textContent,Math.round(r.top),Math.round(r.bottom)]})()")
    pg.keyboard.press('Shift+Tab')
    pg.click('#play');pg.wait_for_timeout(1500)
    R['h_start']=hx(pg)
    pg.keyboard.down('ArrowRight');fps=pg.evaluate(FPS);pg.keyboard.up('ArrowRight')
    R['fps_walk']=fps
    pg.keyboard.press('Space');pg.wait_for_timeout(180)
    R['jump_y']=hx(pg)[1]
    shot(pg,'desktop-03-marche-saut')
    pg.wait_for_timeout(800)
    R['after_walk']=hx(pg)
    objs=st(pg,"__T.INTER.map(o=>({id:o.id,type:o.type,x:o.x,high:!!(o.y&&o.y<300)}))")
    bag=st(pg,"__T.objs.filter(o=>o.bonus).map(o=>({id:o.id,type:o.type,x:o.x,high:false}))")
    route=sorted(objs+bag,key=lambda o:o['x'])
    R['n_inter']=len(objs)
    opened=[];fails=[];panels={}
    for o in route:
        ok=reach(pg,o)
        if not ok:
            fails.append((o['id'],o['type'],o['x'],hx(pg)));continue
        pg.keyboard.press('e');pg.wait_for_timeout(450)
        if not st(pg,"!document.getElementById('panel').hidden"):
            fails.append((o['id'],o['type'],'nopanel'));continue
        info=st(pg,"({title:(document.getElementById('ptitle')||{}).textContent,focus:document.activeElement.id||document.activeElement.className,inert:[document.querySelector('header.top').inert,document.getElementById('classique').inert,document.querySelector('.skip').inert,document.getElementById('pad').inert],card:(()=>{const c=document.querySelector('#panel .card').getBoundingClientRect();return [Math.round(c.top),Math.round(c.bottom),Math.round(c.left),Math.round(c.right)]})(),more:!!document.querySelector('#pbody .more,#pbody [data-more],#pbody .readmore')})")
        panels[o['type']+str(o['id'])]=info
        if o['type']=='welcome': shot(pg,'desktop-04-panneau-1')
        if o['type']=='kiosk' and 'gal' not in R:
            shot(pg,'desktop-04-panneau-3')
            g=pg.query_selector('#pbody .gal button, #pbody button[data-g], #pbody .shots button')
            if g:
                g.click();pg.wait_for_timeout(400)
                R['gal']={'open':st(pg,"!document.getElementById('lb').hidden"),'img':st(pg,"[document.getElementById('lbImg').naturalWidth,document.getElementById('lbCap').textContent]"),'mainInert':st(pg,"document.querySelector('main').inert")}
                pg.keyboard.press('ArrowRight');pg.wait_for_timeout(300)
                R['gal']['next']=st(pg,"document.getElementById('lbCap').textContent")
                pg.keyboard.press('Escape');pg.wait_for_timeout(300)
                R['gal']['closed']=st(pg,"document.getElementById('lb').hidden");R['gal']['panelStill']=st(pg,"!document.getElementById('panel').hidden");R['gal']['focus']=st(pg,"document.activeElement.tagName+'.'+document.activeElement.className")
            else: R['gal']='no gallery button found: '+st(pg,"[...document.querySelectorAll('#pbody button')].map(b=>b.className+'|'+b.textContent.slice(0,20)).join(' ; ')")
        last = o is route[-1]
        if last:
            pg.click('#pclose')
        else:
            pg.keyboard.press('Escape')
        pg.wait_for_timeout(500)
        if not st(pg,"document.getElementById('panel').hidden"):fails.append((o['id'],'notclosed'))
        opened.append(o['type']+str(o['id']))
    R['opened']=opened;R['fails']=fails;R['panels']=panels
    R['inert_after']=st(pg,"[document.querySelector('header.top').inert,document.getElementById('classique').inert]")
    R['xptxt']=st(pg,"document.getElementById('xptxt').textContent")
    R['stats']=st(pg,"[__T.found.size,__T.commits,__T.squashed]")
    pg.wait_for_timeout(600)
    R['end']=st(pg,"""(()=>{const e=document.getElementById('end');const r=e.getBoundingClientRect();const bd=e.querySelector('.badge').getBoundingClientRect();const q=e.querySelector('.qin');return {open:e.open,top:Math.round(r.top),bottom:Math.round(r.bottom),vh:innerHeight,badgeTop:Math.round(bd.top),sh:q.scrollHeight,ch:q.clientHeight,esh:e.scrollHeight,ech:e.clientHeight,scrollTop:e.scrollTop,focus:document.activeElement.tagName+'.'+document.activeElement.className+'|'+document.activeElement.textContent.slice(0,40),txt:e.innerText.slice(0,600)}})()""")
    R['fps_end']=pg.evaluate(FPS)
    shot(pg,'desktop-05-fin-niveau')
    pg.keyboard.press('Escape');pg.wait_for_timeout(300)
    R['end_esc']=st(pg,"[document.getElementById('end').open,document.activeElement.tagName+'#'+document.activeElement.id,__T.paused]")
    pg.wait_for_timeout(2500)
    pg.reload();pg.wait_for_timeout(1500)
    R['reload']=st(pg,"({found:__T.found.size,x:Math.round(__T.hero.x),play:document.getElementById('playLbl').textContent,restartVisible:!document.getElementById('restart').hidden,xptxt:document.getElementById('xptxt').textContent})")
    pg.click('#play');pg.wait_for_timeout(1200)
    st(pg,"__T.showEnd()");pg.wait_for_timeout(400)
    R['end_reopen']=st(pg,"document.getElementById('end').open")
    pg.mouse.click(5,5);pg.wait_for_timeout(300)
    R['end_outside']=st(pg,"[document.getElementById('end').open,document.activeElement.tagName+'#'+document.activeElement.id]")
    st(pg,"__T.showEnd()");pg.wait_for_timeout(400)
    pg.click('#endClose');pg.wait_for_timeout(300)
    R['end_keep']=st(pg,"[document.getElementById('end').open,document.activeElement.tagName+'#'+document.activeElement.id]")
    st(pg,"__T.showEnd()");pg.wait_for_timeout(400)
    pg.click('#endRestart');pg.wait_for_timeout(600)
    R['end_restart']=st(pg,"[document.getElementById('end').open,document.activeElement.tagName+'#'+document.activeElement.id,__T.found.size,Math.round(__T.hero.x),document.getElementById('xptxt').textContent,__T.paused]")
    pg.keyboard.down('ArrowRight');pg.wait_for_timeout(500);pg.keyboard.up('ArrowRight')
    R['after_restart_move']=hx(pg)
    pg.keyboard.press('c');pg.wait_for_timeout(300)
    R['sheet']=st(pg,"document.getElementById('sheet').open");pg.keyboard.press('Escape');pg.wait_for_timeout(200)
    R['sheet_closed']=not st(pg,"document.getElementById('sheet').open")
    R['log']=log
    print(json.dumps(R,ensure_ascii=False,indent=1))
    b.close()
