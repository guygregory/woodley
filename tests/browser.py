"""Exercise the built atlas in real Chromium. No pupil information is used.

Run from the repository root with Python Playwright and Chromium installed.
Default to an ephemeral localhost server. Pass --url to test a deployment.
"""
import argparse
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import math
import os
from pathlib import Path
import shutil
import threading
import time
from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--url')
parser.add_argument('--suite', choices=['core','registration','flat','small','direct','failure','classroom','gallery','all'], default='all')
parser.add_argument('--screens', action='store_true')
args=parser.parse_args()
SHOTS=ROOT/'.test-output'/'screens'

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass

@contextmanager
def address():
    if args.url:
        yield args.url
    else:
        with ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT))) as server:
            threading.Thread(target=server.serve_forever,daemon=True).start()
            try:
                yield f'http://127.0.0.1:{server.server_port}/'
            finally:
                server.shutdown()

def fragment(p):
    return {k:v[0] for k,v in parse_qs(urlparse(p.url).fragment).items()}

def check(p,condition):
    p.wait_for_function('()=>('+condition+')',timeout=75000)

def draw(p,year=None):
    p.evaluate('new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve(true))))')
    check(p,"document.body.dataset.ready && document.body.getAttribute('aria-busy')==='false'")
    if year:check(p,'document.querySelector("#map").dataset.year==='+repr(str(year)))

def click(p,k,v=None,parent=None):
    scope=parent or ('#sheet' if p.locator('dialog').is_visible() else 'body')
    selector='button[data-do="'+k+'"]'+('[data-val="'+str(v)+'"]' if v is not None else '')
    p.locator(scope).locator(selector).filter(visible=True).first.click(timeout=12000)

def shot(p,n):
    if not args.screens:return
    SHOTS.mkdir(exist_ok=True,parents=True)
    p.screenshot(path=str(SHOTS/(n+'.png')))

def report(p,n):
    print(n,p.evaluate("({mode:document.body.dataset.ready,backend:document.querySelector('#map').dataset.backend,year:document.querySelector('#map').dataset.year})"),flush=True)

def test_core(p,base):
    start=time.monotonic()
    p.goto(base,wait_until='domcontentloaded')
    draw(p,1967)
    report(p,'Opening view %.1f s'%(time.monotonic()-start))
    assert p.locator('body').get_attribute('data-ready')=='3d'
    assert int(p.locator('#map').get_attribute('data-assets'))>=193
    assert 'Rivermead Primary School' in p.locator('#story').inner_text()
    assert p.locator('#world').is_visible()
    shot(p,'rivermead')
    initial=fragment(p)
    click(p,'compare')
    draw(p,1967)
    assert fragment(p)['compare']=='1932' and fragment(p)['view']==initial['view']
    assert p.locator('#earlier').is_visible()
    shot(p,'swipe')
    handle=p.locator('#rule span').bounding_box()
    x,y=handle['x']+handle['width']/2,handle['y']+handle['height']/2
    p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+155,y,steps=8);p.mouse.up()
    split=int(fragment(p)['split'])
    assert 55<split<95, ('dragging handle',split)
    p.locator('#wipe').focus();p.keyboard.press('ArrowLeft')
    assert int(fragment(p)['split'])==split-1
    click(p,'swap');draw(p,1932)
    assert fragment(p)['compare']=='1967' and fragment(p)['view']==initial['view']
    click(p,'compare',parent='#comparison');draw(p,1932)
    assert not p.locator('#earlier').is_visible()
    click(p,'home');draw(p,1967)
    click(p,'pictures')
    assert p.locator('.panel').count()==2 and p.locator('#answer').is_hidden()
    assert 'two holes' not in p.locator('#sheetTitle').inner_text().lower()
    click(p,'hint');assert 'Trace' in p.locator('#answer').inner_text()
    click(p,'answer');assert 'courtyards' in p.locator('#answer').inner_text()
    shot(p,'evidence')
    click(p,'zoom-panel','1')
    click(p,'magnify',1);assert '%' in p.locator('#fit').inner_text()
    p.keyboard.press('Escape')
    assert p.locator('#answer').is_hidden()
    click(p,'teacher')
    assert p.locator('dialog a[href*="maps.nls.uk"]').count()>=2
    click(p,'dismiss');assert fragment(p)['view']==initial['view']
    click(p,'layers')
    p.locator('label.switch').nth(1).click()
    click(p,'dismiss')
    check(p,'document.querySelectorAll("#traces polygon").length>1')
    click(p,'basis',parent='#mapnote');check(p,'document.querySelector("dialog").innerText.includes("84.7")')
    click(p,'basis','SeniorSchool',parent='dialog')
    assert p.locator('dialog [data-do="asset"]').get_attribute('data-val')=='courts-1967'
    assert 'S12' in p.locator('dialog .clue-proof').inner_text()
    shot(p,'model-note')
    click(p,'asset','courts-1967')
    check(p,'document.querySelector("#zoom-image img").naturalWidth>0')
    click(p,'back')
    click(p,'back')
    click(p,'switch-traces');draw(p)
    click(p,'flat');draw(p)
    assert p.locator('body').get_attribute('data-ready')=='plan'
    click(p,'flat');draw(p)
    assert p.locator('body').get_attribute('data-ready')=='3d'
    click(p,'saved')
    p.fill('#view-title','Private test <b> only');p.locator('#name-view button').click()
    assert '<b> only' in p.locator('dialog').inner_text()
    click(p,'dismiss')
    click(p,'places');click(p,'place','road');draw(p,1967)
    assert fragment(p)['place']=='road'
    shot(p,'street')
    click(p,'compare');draw(p)
    assert fragment(p)['compare']=='1959'
    click(p,'share')
    url=p.locator('#share-url').input_value()
    assert url.startswith('https://woodley.guygregory.com/') and 'Private' not in url
    click(p,'dismiss')
    click(p,'saved');click(p,'recall','0');draw(p)
    assert fragment(p)==initial
    click(p,'saved');click(p,'remove-view','0');click(p,'delete-view','0')
    assert 'Private test' not in p.locator('dialog').inner_text()
    click(p,'dismiss')
    click(p,'layers')
    click(p,'credits')
    for name in ['Rivermead-1967','Woodley-1967','School-2026','Loddon-2026']:
        a=p.locator(f'dialog a[href="models/{name}.blend"]')
        assert a.count()==1 and a.is_visible()
    click(p,'dismiss')
    p.goto(base+'#pair=playground');draw(p,2026)
    assert fragment(p)['place']=='school'
    assert p.locator('body').get_attribute('data-ready')=='3d'
    assert 'zigzag' in p.locator('#story').inner_text().lower()
    shot(p,'school-play')
    click(p,'pictures')
    assert p.locator('#answer').is_hidden()
    assert p.locator('dialog img[src$="playground.webp"]').is_visible()
    click(p,'answer')
    assert 'tubes' in p.locator('#answer').inner_text()
    click(p,'teacher')
    assert p.locator('dialog a[href$="Rivermead-25_04_24-2.jpg"]').count()>=1
    assert p.locator('dialog a[href$="Rivermead-25_04_24-5.jpg"]').count()>=1
    assert p.locator('dialog a[href$="Round-Up_4_September.pdf#page=4"]').count()>=1
    click(p,'dismiss');click(p,'compare');draw(p,2026)
    assert fragment(p)['compare']=='1967'
    print('Core camera, two dates, private saved view, 3D and evidence passed',flush=True)

def test_registration(p,base):
    p.goto(base);draw(p,1967)
    initial=fragment(p)
    click(p,'pictures')
    click(p,'overlay','courts-1967')
    draw(p,1967)
    assert fragment(p)['view'].endswith(',0,90') and fragment(p)['fade']=='60'
    scan=p.locator('#sheet-scan')
    check(p,'document.querySelector("#sheet-scan").naturalWidth>0')
    assert scan.is_visible() and p.locator('#story').is_hidden()
    shot(p,'overlay')
    b=scan.bounding_box()
    click(p,'blend','0')
    assert scan.evaluate('e=>e.style.opacity')=='0'
    p.locator('#opacity').focus()
    p.keyboard.press('End')
    assert scan.evaluate('e=>e.style.opacity')=='1'
    assert fragment(p)['fade']=='100'
    click(p,'year','1932');draw(p,1932)
    assert scan.bounding_box()==b
    assert '1967' in p.locator('.which-sheet').inner_text()
    click(p,'registration')
    assert 'printed grid' in p.locator('#sheetBody').inner_text()
    assert p.locator('dialog a[href*="maps.nls.uk"]').count()>0
    click(p,'dismiss')
    click(p,'end-overlay');draw(p,1967)
    assert p.locator('#answer').is_hidden() and p.locator('dialog').is_visible()
    click(p,'dismiss');assert fragment(p)==initial
    click(p,'flat');draw(p,1967)
    click(p,'class');click(p,'all-surveys')
    lst=p.locator('.map-choice').evaluate_all('a=>a.map(e=>[e.dataset.val,e.dataset.area])')
    assert len(set(row[0] for row in lst))==56
    assert len(set(row[1] for row in lst))==10
    click(p,'overlay','farm-1959');draw(p,1959)
    assert fragment(p)['place']=='road'
    click(p,'surveys')
    click(p,'overlay','junction-1965');draw(p,1965)
    assert fragment(p)['place']=='road'
    for id in sorted({row[0] for row in lst}):
        p.goto(base+'#mode=2d&sheet='+id+'&fade=73');draw(p)
        check(p,'document.querySelector("#sheet-scan").naturalWidth>0')
        assert scan.get_attribute('data-id')==id
        b=scan.bounding_box()
        assert b['x']>=-2 and b['y']>=0 and b['width']>25 and b['height']>25,(id,b)
        assert b['x']+b['width']<=p.viewport_size['width']+2,(id,b)
        assert b['y']+b['height']<=p.locator('#timeline').bounding_box()['y']+1,(id,b)
        assert scan.evaluate('e=>e.style.opacity')=='0.73'
    p.goto(base+'#mode=2d&sheet=school-1938-additions');draw(p,1938)
    click(p,'registration')
    assert '6 June 1939' in p.locator('#sheetBody').inner_text()
    assert 'pairs of landmarks' in p.locator('#sheetBody').inner_text()
    assert p.locator('dialog a[href*=undefined]').count()==0
    click(p,'dismiss')
    click(p,'year','1939');draw(p,1939)
    assert fragment(p)['sheet']=='school-1938-additions'
    shot(p,'overlay-1938')
    p.set_viewport_size({'width':320,'height':650})
    p.goto(base+'#mode=2d&sheet=moor-1967-68&fade=66');p.wait_for_timeout(220);draw(p,1968)
    shot(p,'overlay-small')
    assert p.locator('.survey-controls').evaluate('e=>e.scrollWidth-e.clientWidth')<3
    assert p.locator('.survey-controls').bounding_box()['x']>=0
    p.locator('#opacity').focus();p.keyboard.press('Escape')
    assert scan.is_hidden()
    print('Map overlays, history callouts and all 56 extracts at 10 places passed',flush=True)


def test_flat(p,base):
    p.goto(base+'#mode=2d');draw(p,1967)
    for key in ['road','bridge','companions','fields','showcase','precinct','crockhamwell','library','oakwood','school']:
        click(p,'places');click(p,'place',key);draw(p)
        assert fragment(p)['place']==key
        assert p.locator('#story .primary').is_visible()
        assert p.locator('#story .clue-thumb').is_visible()
    click(p,'years');p.locator('#year-num').fill('1939');p.locator('#pick-year button').click()
    draw(p,1939)
    assert fragment(p)['pair']=='first-day'
    click(p,'pictures');click(p,'teacher')
    assert p.locator("dialog a[href$='1900-1939-17.png']").count()>=1
    click(p,'dismiss')
    click(p,'step',1);draw(p,1956)
    p.locator('#year').focus();p.keyboard.press('ArrowRight');draw(p,1957)
    track=p.locator('#track').bounding_box()
    p.mouse.click(track['x']+track['width']*7/12,track['y']+18)
    draw(p,1965)
    click(p,'year','1974');draw(p,1974)
    init=fragment(p)['view']
    p.mouse.move(595,202);p.mouse.down();p.mouse.move(702,281,steps=4);p.mouse.up()
    draw(p);changed=fragment(p)['view']
    assert changed!=init
    p.mouse.move(585,240);p.mouse.wheel(0,150)
    p.wait_for_timeout(300);draw(p)
    assert float(fragment(p)['view'].split(',')[2])>float(changed.split(',')[2])
    click(p,'angle');p.locator('#heading').focus();p.keyboard.press('Home');click(p,'dismiss');draw(p)
    assert float(fragment(p)['view'].split(',')[3])==0
    click(p,'reset');draw(p)
    assert fragment(p)['view']==init
    click(p,'layers');click(p,'measure')
    p.mouse.click(522,238);p.mouse.click(635,393)
    assert 'm across' in p.locator('#tape-text').inner_text()
    click(p,'stop-measure')
    click(p,'overview');draw(p)
    assert p.locator('.pin:not(.minor)').count()>=6
    shot(p,'overview')
    click(p,'class');click(p,'trail-detail','walk');click(p,'start-trail','walk')
    assert fragment(p)['pair']=='name'
    for item in ['appears','first-day','courts']:
        click(p,'lesson-step','1');assert fragment(p)['pair']==item
    click(p,'lesson-step','1')
    assert 'One last question'.lower() in p.locator('dialog').inner_text().lower()
    click(p,'end-trail');assert 'trail' not in fragment(p)
    click(p,'class');click(p,'archive','all')
    assert p.locator('#resultsCount').inner_text()=='186 results'
    p.locator('#area').select_option('school')
    p.fill('#query','1939')
    assert 'five classes' in p.locator('#results').inner_text()
    p.locator('#kind').select_option('sources')
    p.fill('#query','S01')
    assert p.locator('dialog .citation').count()>=1
    p.fill('#query','');p.locator('#kind').select_option('assets');p.locator('#area').select_option('')
    assert p.locator('#results .asset-grid button').count()==75
    click(p,'asset','courts-1967')
    assert p.locator('#zoom-image img').is_visible()
    click(p,'dismiss')
    click(p,'places');click(p,'place','fields')
    draw(p,2007)
    click(p,'weather','normal')
    assert fragment(p)['water']=='normal'
    click(p,'year','1959');click(p,'weather','dry')
    assert fragment(p)['water']=='dry'
    click(p,'play');assert p.locator('#play').get_attribute('aria-pressed')=='true'
    click(p,'play');assert p.locator('#play').get_attribute('aria-pressed')=='false'
    click(p,'places');p.locator('#keep').check();click(p,'place','school');draw(p,1959)
    assert fragment(p)['year']=='1959'
    click(p,'year','2026');click(p,'layers');p.locator('label.switch').nth(2).click()
    click(p,'dismiss');draw(p,2026)
    assert p.locator('#traces ellipse').count()>=2
    assert 'plans=on' in p.url
    copy=p.url
    p.reload();draw(p,2026)
    assert p.url==copy
    print('All locations, years, trails, search, measurement and input checks passed',flush=True)

def test_small(p,base):
    p.goto(base+'#place=school');draw(p)
    assert p.locator('#mini').is_visible()
    assert p.locator('#world').is_visible()
    shot(p,'phone')
    p.locator('#mini [data-do="expand"]').tap()
    assert p.locator('#story').is_visible()
    p.locator('#story [data-do="pictures"]').tap()
    assert p.locator('dialog').is_visible()
    shot(p,'phone-evidence')
    click(p,'teacher');click(p,'dismiss');click(p,'minimise')
    click(p,'compare');draw(p)
    slider=p.locator('#rule span').bounding_box()
    x=slider['x']+slider['width']/2;y=slider['y']+slider['height']/2
    cdp=p.context.new_cdp_session(p)
    def touch(event,points):
        cdp.send('Input.dispatchTouchEvent',{'type':event,'touchPoints':[{'x':x0,'y':y0} for x0,y0 in points]})
    touch('touchStart',[(x,y)]);touch('touchMove',[(x+99,y)]);touch('touchEnd',[])
    check(p,'Number(document.querySelector("#wipe").value)>60')
    click(p,'compare',parent='#comparison')
    click(p,'flat');draw(p)
    touch('touchStart',[(100,280),(200,280)])
    touch('touchMove',[(74,246),(240,289)]);touch('touchEnd',[]);draw(p)
    assert float(fragment(p)['view'].split(',')[2])<180,fragment(p)
    for w,h in [(320,640),(390,844),(740,790),(768,1024),(820,510),(1024,768),(1200,700),(1920,1080)]:
        p.set_viewport_size({'width':w,'height':h});p.wait_for_timeout(210);draw(p)
        for key in ['#masthead','#timeline','#mapnote','#story','#mini','#tools']:
            a=p.locator(key)
            if not a.is_visible():continue
            delta=a.evaluate('(el)=>el.scrollWidth-el.clientWidth')
            assert delta<4,(w,h,key,delta)
    print('Touch comparison, pinch and responsive layouts passed',flush=True)

def test_direct(p,base):
    p.add_init_script('Object.defineProperty(window,"Worker",{value:undefined});')
    p.goto(base+'#place=oakwood');draw(p,2026)
    report(p,'Direct WebGL')
    assert p.locator('#map').get_attribute('data-backend')=='direct'
    shot(p,'direct')

def test_failure(p,base):
    p.add_init_script('Object.defineProperty(window,"Worker",{value:undefined}); const get=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(k,...a){return k==="webgl2"?null:get.call(this,k,...a)}')
    p.goto(base);draw(p,1967)
    assert p.locator('#plan').is_visible() and p.locator('#flat').is_disabled()
    click(p,'pictures');click(p,'answer')
    assert 'courtyards' in p.locator('#answer').inner_text()
    print('WebGL-disabled fallback passed',flush=True)

def test_classroom(p,base):
    # Load just the document, then exercise the reader with the network disconnected.
    url=base.split('?')[0]+'research/classroom/woodley.html'
    p.goto(url+'#pair=playground')
    p.context.set_offline(True)
    assert 'crawl' in p.locator('#question').inner_text()
    assert p.locator('#tell').get_attribute('aria-pressed')=='false'
    assert p.locator('#pair .reconstruction img').evaluate('img=>img.naturalWidth>300 && img.src.startsWith("data:")')
    assert p.locator('#jump option').count()==25
    shot(p,'classroom-play')
    p.locator('#tell').click()
    assert 'six' not in p.locator('#clue').inner_text()
    assert 'tyres' in p.locator('#clue').inner_text()
    p.locator('#notes').click()
    assert 'six tyres' in p.locator('#contents').inner_text()
    assert p.locator('#contents a[href$="Round-Up_4_September.pdf#page=4"]').count()>=1
    p.locator('#close').click()
    p.set_viewport_size({'width':390,'height':844})
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    shot(p,'classroom-mobile')
    p.locator('#back').click()
    assert p.locator('#picks button').count()==11 # Ten places and All
    assert 'Showcase Roundabout' in p.locator('#picks').inner_text()
    p.goto(url+'#records&place=school&q=tunnels')
    assert '2026' in p.locator('#recordResults').inner_text()
    p.goto(url+'#records&pictures')
    p.wait_for_selector('[data-project]')
    assert p.locator('#recordResults [data-project]').count()==75
    print('Classroom download, reconstruction, teacher links and mobile width passed',flush=True)


def test_gallery(p,base):
    p.goto(base);draw(p)
    for key in ['school','road','bridge','companions','fields','showcase','precinct','crockhamwell','library','oakwood','school']:
        click(p,'places');click(p,'place',key)
        draw(p)
        assert p.locator('#world').is_visible() and fragment(p)['place']==key
        assert p.locator('#world').evaluate('c=>c.getContext("2d")?.getImageData(c.width/2,c.height/2,1,1).data[3]===255')
        shot(p,'gallery-'+key)
        print(key,fragment(p)['year'],flush=True)
    click(p,'overview');draw(p);shot(p,'wide')
    print('All ten 3D views plus the overview passed',flush=True)

with address() as base,sync_playwright() as api:
    browser=api.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium'),
                                args=['--enable-unsafe-swiftshader','--disable-dev-shm-usage'])
    for suite in ['core','registration','flat','small','direct','failure','classroom','gallery']:
        if args.suite not in ('all',suite):continue
        w,h=(390,844) if suite=='small' else (1144,751)
        errors=[]
        page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=suite=='small')
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('response',lambda r:errors.append(f'{r.status} {r.url}') if r.status>=400 else None)
        page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        try:
            globals()['test_'+suite](page,base)
            assert not errors,errors
        except Exception:
            shot(page,'failure-'+suite)
            print('Failure at',page.url,errors,flush=True)
            raise
        finally:page.close()
    browser.close()
