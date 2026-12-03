import json, re, time
URL='http://localhost:8080/'
import os
URL=os.environ.get('TEST_URL',URL)
OUT=os.path.join(os.environ.get('TEST_OUT','/tmp/portfolio-tests'),'')
os.makedirs(OUT,exist_ok=True)
HOOK="window.__T={get hero(){return hero},get near(){return near},get found(){return found},objs,INTER,coins,bugs,showEnd:()=>showEnd(),get paused(){return paused},get commits(){return commits},get squashed(){return squashed},get lemur(){return lemur},get toastQ(){return toastQ},get sessT(){return sessT},get moved(){return moved},get started(){return started}};"
def inject(route):
    r=route.fetch();body=r.text()
    body=body.replace("let actQ=false,","let actQ=false,",1)
    i=body.index("let actQ=false,");j=body.index("\n",i)
    body=body[:j+1]+HOOK+"\n"+body[j+1:]
    route.fulfill(response=r,body=body)
def mk(p,w,h,touch=False,locale='en-US',hook=True):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,locale=locale,device_scale_factor=1)
    log={'console':[],'pageerror':[],'reqfail':[],'http4xx':[]}
    pg=ctx.new_page()
    pg.on('console',lambda m: log['console'].append(m.type+': '+m.text[:200]) if m.type in('error','warning') else None)
    pg.on('pageerror',lambda e: log['pageerror'].append(str(e)[:300]))
    pg.on('requestfailed',lambda r: log['reqfail'].append(r.url[:100]+' '+(r.failure or '')))
    pg.on('response',lambda r: log['http4xx'].append(str(r.status)+' '+r.url[:100]) if r.status>=400 else None)
    if hook: pg.route(re.compile(r'^'+re.escape(URL)+r'(index\.html)?(\?.*)?$'),inject)
    return b,ctx,pg,log
def shot(pg,name): pg.screenshot(path=OUT+name+'.png')
