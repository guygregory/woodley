"""Exercise the built atlas in real Chromium. No pupil information is used.

Run from the repository root with Python Playwright and Chromium installed.
Default to an ephemeral localhost server. Pass --url to test a deployment.
"""
import argparse
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import math
import json
import os
from pathlib import Path
import shutil
import threading
import time
from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
def get_data(name):
    return json.loads((ROOT/'research/data'/(name+'.json')).read_text())
parser=argparse.ArgumentParser()
parser.add_argument('--url')
parser.add_argument('--suite', choices=['core','registration','clues','flat','small','direct','failure','classroom','showcase','green','gallery','scenes','all'], default='all')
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

def test_green(p,base):
    # Choose the two rows separately in the plan, including their rotated
    # footprints. The lane between the rows must stay selectable as ground.
    p.goto(base+'#place=road&year=2027&view=476715.26,172159.07,33,18.46,90&mode=2d&labels=off&card=off')
    draw(p,2027)
    assert p.locator('body').get_attribute('data-ready')=='plan'
    shot(p,'west-plan')
    rect=p.locator('#map').bounding_box()
    x=rect['x']+rect['width']/2
    height=p.locator('#timeline').bounding_box()['y']-rect['y']-18
    y=rect['y']+height/2
    step=min(rect['width'],height*1.62)/33
    p.mouse.click(x,y)
    assert not p.locator('dialog').is_visible()
    for direction in [-1,1]:
        p.mouse.click(x+direction*5.9*step,y)
        p.locator('dialog').wait_for(state='visible',timeout=6000)
        text=p.locator('dialog .clue-proof').inner_text()
        assert 'D77' in text and 'six doors' in text,text
        click(p,'dismiss')
    print('Both rows select the western garage record and the lane stays clear',flush=True)
    click(p,'flat')
    draw(p,2027)
    assert p.locator('body').get_attribute('data-ready')=='3d'
    for title,span,other in [('Across the green',128,1974),('The six garage doors',31,1967),
                             ('Opposite the six garages',32,1967),('Between the two trees',44,1974),
                             ('New roofs along the green',48,1974)]:
        click(p,'saved')
        p.locator('button[data-do="extra"]').filter(has_text=title).click()
        draw(p,2027)
        state=fragment(p)
        assert state['place']=='road' and float(state['view'].split(',')[2])==span,state
        shot(p,'green-'+str(span))
        if span in [31,44,48]:
            click(p,'compare')
            draw(p)
            assert int(fragment(p)['compare'])==other,fragment(p)
            click(p,'compare')
            draw(p)
        print(title,span,'passed',flush=True)
    p.set_viewport_size({'width':390,'height':844})
    p.goto(base+'#place=road&year=2027&view=476734,172110,48,216,57&labels=off&card=off')
    draw(p,2027)
    p.wait_for_timeout(500)
    draw(p,2027)
    shot(p,'green-phone')
    click(p,'basis',parent='#mapnote')
    click(p,'basis','GreenFront',parent='dialog')
    assert 'D66' in p.locator('dialog .clue-proof').inner_text()
    assert 'R44' in p.locator('dialog .clue-proof').inner_text()
    check(p,'document.querySelector("dialog .path-picture img").naturalWidth===1100')
    view=p.locator('dialog .path-picture')
    assert '3D model' in view.inner_text() and 'between the trees' in view.inner_text()
    assert 'green-path.webp' in view.locator('a').get_attribute('href')
    shot(p,'green-roof-note')
    print('Mobile rooflights linked to plan, report and rendered path view',flush=True)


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
    click(p,'scenes','courts')
    assert fragment(p)['scene']=='courts'
    click(p,'back')
    assert p.locator('dialog a[href*="maps.nls.uk"]').count()>=2
    click(p,'dismiss');assert fragment(p)['view']==initial['view']
    click(p,'layers')
    p.locator('label.switch').nth(1).click()
    click(p,'dismiss')
    check(p,'document.querySelectorAll("#traces polygon").length>1')
    click(p,'basis',parent='#mapnote')
    width=json.loads((ROOT/'map/models/inventory.json').read_text())['dimensions']['SeniorSchool'][0]
    assert f'{width:.1f} metres' in p.locator('dialog').inner_text()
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
    for name in ['Rivermead-1967','Woodley-1967','Road-2027','School-2027','Loddon-2027',
                 'Centre-2027','Loddon-2007','Rivermead-1939','Fields-1974']:
        a=p.locator(f'dialog a[href="models/{name}.blend"]')
        assert a.count()==1 and a.is_visible()
    click(p,'dismiss')
    p.goto(base+'#pair=playground');draw(p,2027)
    assert fragment(p)['place']=='school'
    assert p.locator('body').get_attribute('data-ready')=='3d'
    assert 'zigzag' in p.locator('#story').inner_text().lower()
    shot(p,'school-play')
    click(p,'pictures')
    assert p.locator('#answer').is_hidden()
    assert p.locator('dialog img[src*="playground.webp"]').is_visible()
    click(p,'answer')
    assert 'tubes' in p.locator('#answer').inner_text()
    click(p,'teacher')
    assert p.locator('dialog a[href$="Rivermead-25_04_24-2.jpg"]').count()>=1
    assert p.locator('dialog a[href$="Rivermead-25_04_24-5.jpg"]').count()>=1
    assert p.locator('dialog a[href$="Round-Up_4_September.pdf#page=4"]').count()>=1
    click(p,'dismiss');click(p,'compare');draw(p,2027)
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
    assert len(set(row[0] for row in lst))==len(get_data("maps"))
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
    print('Map overlays, history callouts and all registered extracts at 10 places passed',flush=True)


def test_clues(p,base):
    p.goto(base+'#mode=2d&sheet=school-1938-additions');draw(p,1938)
    click(p,'find-ink');draw(p)
    assert fragment(p)['clue']=='on' and fragment(p)['fade']=='100'
    assert 'black shape' in p.locator('#ink-text').inner_text()
    q=p.url
    r=p.locator('#ink-ring')
    assert r.is_hidden()
    click(p,'reveal-ink');draw(p)
    assert 'June 1939' in p.locator('#ink-text').inner_text()
    assert r.is_visible() and p.url==q
    shot(p,'find-school')
    click(p,'see-ink');draw(p,1939)
    assert fragment(p)['fade']=='0' and r.is_visible()
    shot(p,'match-school')
    click(p,'see-ink');draw(p,1939)
    assert fragment(p)['fade']=='100'
    click(p,'reveal-ink');draw(p)
    assert r.is_hidden()
    click(p,'close-ink');draw(p)
    assert 'clue' not in fragment(p) and fragment(p)['year']=='1939'
    # Simulate an old control updating after navigation but before the
    # hashchange event, as can happen while turning a phone sideways.
    p.evaluate("""()=>{
        location.hash='mode=2d&sheet=road-clue-1965&clue=on';
        document.querySelector('[data-do="blend"][data-val="0"]').click();
    }""")
    check(p,'location.hash.includes("sheet=road-clue-1965") && document.querySelector("#ink-text")?.offsetHeight')
    draw(p,1965)
    assert fragment(p)['clue']=='on'
    for w,h,id in [(320,635,'roundabout-1974'),(390,844,'road-clue-1965'),(393,703,'boat-house-1932'),
                  (740,390,'pool-1974'),(844,390,'school-1967'),(1024,768,'courts-1967')]:
        p.set_viewport_size({'width':w,'height':h})
        p.goto(base+'#mode=2d&sheet='+id+'&clue=on')
        draw(p)
        assert r.is_hidden()
        click(p,'reveal-ink');draw(p)
        check(p,'document.querySelector("#sheet-scan").naturalWidth>0')
        assert p.locator('#sheet-scan').get_attribute('src').endswith('/clues/'+id+'.jpg')
        b=r.bounding_box()
        assert b['x']>=0 and b['x']+b['width']<=w and b['width']>10,(id,b)
        assert b['y']+b['height']<=p.locator('#timeline').bounding_box()['y'],(id,b)
        ui=p.locator('#survey-ui').bounding_box()
        assert b['y']>ui['y']+ui['height']-1,(id,b,ui)
        assert p.locator('#survey-ui').evaluate('e=>e.scrollWidth-e.clientWidth')<=3,(id,ui)
        shot(p,'find-'+id)
    click(p,'fit-scan');draw(p)
    assert r.is_hidden() and 'clue' not in fragment(p)
    # The label must follow the landing and leave with it at the widening.
    for year in [1910,1932,1937,1938,1959]:
        p.goto(base+f'#mode=2d&place=bridge&year={year}&view=476543,171539,52,0,87&card=off')
        draw(p,year)
        shed=p.get_by_role('button',name='Boat house',exact=True)
        assert shed.count()==int(year<1938),year
        if year<1938:
            shed.click()
            scan='boat-house-1910' if year<1932 else 'boat-house-1932'
            assert p.locator('#zoom-area img').get_attribute('src').endswith(scan+'.jpg')
            click(p,'dismiss')
    print('Hidden answers, original ink, date switches and portrait and landscape question layouts passed',flush=True)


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
    assert p.locator('#resultsCount').inner_text()==str(len(get_data('timeline')))+' results'
    p.locator('#area').select_option('school')
    p.fill('#query','1939')
    assert 'five classes' in p.locator('#results').inner_text()
    p.locator('#kind').select_option('sources')
    p.fill('#query','S01')
    assert p.locator('dialog .citation').count()>=1
    p.fill('#query','');p.locator('#kind').select_option('assets');p.locator('#area').select_option('')
    assert p.locator('#results .asset-grid button').count()==len(get_data('maps'))+len(get_data('photos'))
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
    click(p,'year','2027');click(p,'layers');p.locator('label.switch').nth(2).click()
    click(p,'dismiss');draw(p,2027)
    assert p.locator('#traces ellipse').count()>=2
    assert 'plans=on' in p.url
    copy=p.url
    p.reload();draw(p,2027)
    assert p.url==copy
    print('All locations, years, trails, search, measurement and input checks passed',flush=True)

def test_small(p,base):
    p.goto(base+'#place=school');draw(p)
    assert p.locator('#mini').is_visible()
    assert p.locator('#world').is_visible()
    shot(p,'phone')
    p.locator('#mini [data-do="expand"]').tap()
    assert p.locator('#story').is_visible()
    # Tap the same two screen positions, even when the place title wraps.
    # Looking up a fresh button for each tap would hide a moving target.
    places=get_data('places')['places']
    index=next(i for i,item in enumerate(places) if item['id']=='school')
    arrows={}
    for step in (-1,1):
        box=p.locator(f'#story [data-do="cycle"][data-val="{step}"]').bounding_box()
        arrows[step]=(box['x']+box['width']/2,box['y']+box['height']/2)
    for step in [-1,-1,1,1]+[1]*len(places):
        p.touchscreen.tap(*arrows[step])
        index=(index+step)%len(places)
        assert p.locator('#story').is_visible()
        assert p.inner_text('#story .place-title')==places[index]['name']
        state=fragment(p)
        assert state['place']==places[index]['id'] and state['year']=='1967',state
    draw(p,1967)
    shot(p,'phone-places')
    p.locator('#story [data-do="pictures"]').tap()
    assert p.locator('dialog').is_visible()
    shot(p,'phone-evidence')
    click(p,'teacher');click(p,'dismiss');click(p,'minimise')
    assert p.locator('#story').is_hidden() and p.locator('#mini').is_visible()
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
    p.set_viewport_size({'width':320,'height':568})
    p.goto(base+'#place=fields&year=1932&mode=2d');draw(p,1932)
    p.locator('#mini [data-do="expand"]').tap()
    assert p.locator('#story .clue-thumb blockquote').is_visible()
    assert p.locator('#story .clue-thumb').evaluate('e=>e.scrollHeight<=e.clientHeight+1')
    p.locator('#story [data-do="minimise"]').tap()
    p.set_viewport_size({'width':390,'height':704})
    p.goto(base+'#scene=chapel&mode=2d');draw(p)
    p.locator('#scene-frame').wait_for()
    frame=p.locator('#scene-frame').bounding_box()
    grip=p.locator('.scene-wipe svg').bounding_box()
    x=grip['x']+grip['width']/2
    y=grip['y']+grip['height']/2
    # Reverse direction without lifting the finger. Check the actual wipe
    # during the drag, including a start on the line above the round grip.
    for start in (y,frame['y']+frame['height']*.3):
        touch('touchStart',[(x,start)])
        for pct in (78,22,50):
            touch('touchMove',[(frame['x']+frame['width']*pct/100,start)])
            check(p,f'Math.round(parseFloat(document.querySelector("#scene-frame").style.getPropertyValue("--split")))==={pct}')
        touch('touchEnd',[])
    # Scrolling towards the evidence must not move the split to the finger.
    right=frame['x']+frame['width']*.8
    touch('touchStart',[(right,y)])
    for dy in (30,65,100):
        touch('touchMove',[(right,y-dy)])
    touch('touchEnd',[])
    check(p,'document.querySelector("#sheetBody").scrollTop>0')
    assert p.input_value('#scene-split')=='50'
    click(p,'dismiss')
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
    p.goto(base+'#place=oakwood');draw(p,2027)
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
    assert p.locator('#jump option').count()==len(get_data('evidence'))
    for index,c in enumerate(get_data('evidence')):
        p.select_option('#jump',value=str(index))
        assert p.inner_text('#question')==c['question']
        p.locator('#notes').click()
        expected=['https://woodley.guygregory.com/#scene='+v['id'] for v in get_data('scenes')
                  if c['id']==v['pair'] or c['id'] in v.get('related',[])]
        assert p.locator('#contents a[href*="#scene="]').evaluate_all('els=>els.map(a=>a.href)')==expected
        p.locator('#close').click()
    p.select_option('#jump',value='24')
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
    assert p.locator('#recordResults [data-project]').count()==len(get_data('maps'))+len(get_data('photos'))
    p.goto(url+'#pair=five-guys')
    assert p.locator('#pair .reconstruction img').count()==2
    assert '2027' in p.locator('#pair').inner_text() and '2017' in p.locator('#pair').inner_text()
    assert p.locator('#pair .reconstruction img').evaluate_all("pics=>pics.every(p=>p.src.startsWith('data:')&&p.naturalWidth>1000)")
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert p.locator('a[href*="#pair=five-guys&year=2017"]').count()>=1
    assert p.locator('a[href*="#pair=five-guys&year=2027"]').count()>=1
    shot(p,'classroom-restaurant')
    p.locator('#notes').click()
    assert p.locator('#contents a[href*="20473998"]').count()>=1
    p.locator('#close').click()
    # Body text can include every option in a select, or none, depending
    # on the browser. Check which card was actually selected and displayed.
    cards={c['id']:c for c in get_data('evidence')}
    for trail in get_data('trails'):
        p.goto(url+'#trail='+trail['id'])
        p.locator('#begin').wait_for()
        if trail['id']=='shapes':
            assert p.locator('#contents a[href$="classroom/shapes.pdf"]').count()==1
        p.locator('#begin').click()
        for index,key in enumerate(trail['cards']):
            card=cards[key]
            assert p.input_value('#jump')==str(index)
            assert p.locator('#jump option:checked').text_content().endswith(' · '+card['name'])
            assert p.inner_text('#question')==card['question']
            p.locator('#next').click()
        assert trail['finish'] in p.locator('#contents').inner_text()
        if trail['id']=='shapes':
            shot(p,'classroom-shapes')
    print('Classroom download, reconstruction, teacher links and mobile width passed',flush=True)


def test_showcase(p,base):
    p.goto(base+'#place=showcase')
    draw(p,2027)
    assert p.locator('#year').get_attribute('max')=='2027'
    assert 'Five Guys' in p.locator('#pins').inner_text()
    click(p,'five-view')
    draw(p,2027)
    assert fragment(p)['pair']=='five-guys' and '2026' in p.locator('#status').text_content()
    assert p.locator('#traces polygon[stroke="#a957a3"]').count()==0
    assert p.locator('#pins [data-do="five-view"]').count()==0
    shot(p,'five-guys')
    click(p,'pictures')
    assert p.locator('#answer').is_hidden()
    check(p,"document.querySelectorAll('dialog .model-exhibit img').length===2 && [...document.querySelectorAll('dialog .model-exhibit img')].every(i=>i.naturalWidth>1000)")
    assert '2017 and 2027' in p.locator('dialog').inner_text()
    assert p.locator('.model-exhibit').evaluate_all('panels=>panels.every(p=>p.nextElementSibling.getBoundingClientRect().bottom<=p.querySelector("img").getBoundingClientRect().top+1)')
    shot(p,'parking-clue')
    click(p,'teacher')
    for part in ['classroom/shapes.pdf','#page=27','#page=3','25803596','25726718','25497029','responsive-gallery-fullscreen']:
        assert p.locator('dialog a[href*="'+part+'"]').count()>=1,part
    click(p,'pictures')
    click(p,'match')
    draw(p,2027)
    assert fragment(p)['compare']=='2017'
    shot(p,'restaurant-comparison')
    click(p,'compare',parent='#comparison')
    draw(p,2027)
    for year in [2025,2026,2027]:
        click(p,'years')
        p.locator('#year-num').fill(str(year))
        p.locator('#pick-year button').click()
        draw(p,year)
        assert fragment(p)['pair']=='five-guys'
        assert ('in January 2026' in p.locator('#story').inner_text())==(year>=2026)
    p.goto(base+'#pair=five-guys&plans=on')
    draw(p,2027)
    for mode in ['3d','2d']:
        if mode=='2d':
            click(p,'flat');draw(p,2027)
        assert p.locator('#traces polygon[stroke="#a957a3"]').count()==24
        shot(p,'restaurant-plans-'+mode)
    click(p,'proposals')
    assert '24 proposed solar panels' in p.locator('dialog').inner_text()
    click(p,'dismiss');click(p,'flat');draw(p,2027)
    p.goto(base+'#pair=cinema')
    draw(p,1996)
    click(p,'compare')
    draw(p,1996)
    assert fragment(p)['compare']=='2027'
    shot(p,'cinema-comparison')
    p.goto(base+'#trail=shapes&step=1&pictures=on')
    for n,(pair,year) in enumerate([('circle',1974),('cinema',1996),('five-guys',2027)],1):
        draw(p,year)
        assert fragment(p)['pair']==pair and fragment(p)['step']==str(n)
        assert p.locator('#answer').is_hidden()
        click(p,'lesson-step',1)
    assert 'time order' in p.locator('dialog').inner_text()
    assert p.locator('dialog a[href$="classroom/shapes.pdf"]').is_visible()
    click(p,'end-trail')
    p.set_viewport_size({'width':390,'height':844})
    p.goto(base+'#pair=five-guys&pictures=on')
    draw(p,2027)
    assert p.locator('dialog .model-exhibit img').count()==2
    assert p.locator('dialog').evaluate('d=>d.scrollWidth<=d.clientWidth+1')
    shot(p,'restaurant-small')
    print('2027 Showcase, cinema and drive-through dates, evidence links and comparisons passed',flush=True)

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

def test_scenes(p,base):
    # A projected model comparison must also work on devices in 2D mode.
    frames=get_data('scenes')
    pins=get_data('scene-pins')
    sources={s['id']:s['url'] for s in get_data('sources')}
    media={x['id']:x for n in ['photos','maps'] for x in get_data(n)}
    loaded=set()
    p.on('response',lambda r:loaded.add(Path(urlparse(r.url).path).name) if '/map/views/' in r.url else None)
    p.goto(base+'#place=school&mode=2d',wait_until='domcontentloaded')
    draw(p)
    assert not loaded
    click(p,'scenes',parent='#story')
    assert fragment(p)['scene'] in {v['id'] for v in frames if v['place']=='school'}
    def visible():
        check(p,"document.querySelectorAll('.scene-frame img').length===2 && [...document.querySelectorAll('.scene-frame img')].every(i=>i.complete&&i.naturalWidth===1485&&i.naturalHeight===900)")
        assert p.locator('#sheetBody').evaluate('el=>el.scrollWidth<=el.clientWidth')
        assert not p.locator('.missing-scene').count()
    visible()
    assert len(loaded)==2,loaded
    assert not p.is_visible('#pin-guide')
    p.click('#pin-toggle')
    # Check every original and every image URL without opening a third party.
    for f in frames:
        slug=f['id']
        p.select_option('#pick-scene',value=slug)
        visible()
        assert fragment(p)['scene']==slug and p.inner_text('#sheetTitle')==f['title']
        assert p.locator('#scene-docs a').count()==len(f['refs'])
        assert p.locator('.scene-source').count()==len(f['assets'])
        assert not p.locator('#scene-answer').evaluate('e=>e.open')
        for item,(k,label) in enumerate(f['assets']):
            b=p.locator('.scene-source').nth(item)
            assert b.get_attribute('data-val')==k and b.locator('img').get_attribute('src')=='research/'+media[k]['file']
        assert p.locator('.scene-frame img').evaluate_all('els=>els.every(i=>i.src.includes("?v="))')
        assert p.is_visible('#pin-guide')
        # Check both sides of every picture without requesting external
        # content. Label buttons must reach even a point behind the split.
        actual=p.locator('#pin-guide').evaluate("""guide=>{
          const frame=document.querySelector('#scene-frame');
          const out=[];
          for(const choice of guide.querySelectorAll('button[data-pin]')){
            choice.click();
            const dot=frame.querySelector('[aria-pressed="true"]');
            const selected=guide.querySelector('.pin-reading');
            const local=selected.querySelector('.pin-source');
            out.push([!!dot&&!dot.hidden,selected.querySelector('p').textContent,
                      selected.querySelector('a').getAttribute('href'),local?.dataset.val??null]);
          }
          return out;
        }""")
        assert actual==[[True,v['text'],sources[v['source']],v.get('image')] for v in pins[slug]],(slug,actual)
    assert len(loaded)==2*len(frames),loaded
    p.select_option('#pick-scene',value='field-gate')
    visible()
    p.locator('.scene-pin').first.focus()
    p.keyboard.press('Enter')
    assert p.input_value('#scene-split')=='50'
    p.click('.pin-source')
    assert p.is_visible('#zoom-area')
    click(p,'back')
    assert p.is_visible('.pin-reading') and p.input_value('#scene-split')=='50'
    assert p.locator('.pin-source').evaluate('e=>document.activeElement===e')
    p.click('#pin-toggle')
    assert not p.is_visible('#pin-guide')
    shot(p,'up-close')
    p.locator('#scene-split').focus()
    p.keyboard.press('ArrowRight')
    assert p.input_value('#scene-split')=='51'
    p.locator('#scene-answer summary').click()
    p.locator('.scene-source').first.click()
    assert p.locator('#zoom-area').is_visible()
    click(p,'back')
    assert p.input_value('#scene-split')=='51'
    assert p.locator('#scene-answer').evaluate('e=>e.open')
    click(p,'share')
    href=p.input_value('#share-url')
    assert href.startswith('https://woodley.guygregory.com/#') and 'scene=field-gate' in href
    assert 'answer' not in href
    click(p,'back')
    p.click('#big-scene')
    assert not p.locator('.scene-notes').is_visible()
    frame=p.locator('#scene-frame').bounding_box()
    grip=p.locator('.scene-wipe svg').bounding_box()
    p.mouse.move(grip['x']+grip['width']/2,grip['y']+grip['height']/2)
    p.mouse.down()
    # On the projector a single pixel is much less than a keyboard step.
    p.mouse.move(grip['x']+grip['width']/2+1,grip['y']+grip['height']/2)
    moved=p.locator('.scene-wipe svg').bounding_box()
    assert abs(moved['x']-grip['x']-1)<.5
    for pct in (25,75,105,-5,51):
        p.mouse.move(frame['x']+frame['width']*pct/100,frame['y']+frame['height']/2,steps=3)
        value=max(0,min(100,pct))
        assert int(p.input_value('#scene-split'))==value
        assert p.locator('[data-show="50"]').get_attribute('aria-pressed')==str(0<value<100).lower()
    p.mouse.up()
    p.click('#big-scene')
    click(p,'scene-map')
    draw(p,2027)
    args=fragment(p)
    assert args['compare']=='1967' and args['split']=='51' and 'scene' not in args,args
    click(p,'compare')
    p.goto(base+'#scene=inn&mode=2d')
    visible()
    assert not p.locator('#scene-answer').evaluate('e=>e.open')
    p.set_viewport_size({'width':390,'height':844})
    visible()
    p.click('[data-show="100"]')
    assert p.input_value('#scene-split')=='100'
    p.click('[data-show="0"]')
    assert p.input_value('#scene-split')=='0'
    p.click('[data-show="50"]')
    shot(p,'up-close-mobile')
    p.click('#pin-toggle')
    p.locator('.scene-pin').first.click()
    assert p.input_value('#scene-split')=='50'
    assert p.locator('.pin-source').get_attribute('data-val')=='boat-house-1932'
    for w,h,guide in [(667,360,'.scene-notes'),(320,568,'.scene-pair'),(390,844,'.scene-pair')]:
        p.set_viewport_size({'width':w,'height':h})
        p.locator(guide+' #pin-guide').wait_for(state='visible')
        assert p.is_visible('.pin-reading') and p.input_value('#scene-split')=='50'
        assert p.locator('#sheetBody').evaluate('b=>b.scrollWidth<=b.clientWidth+1')
        if w==667:
            p.locator('.pin-choices button').nth(1).click()
            assert 'Tall chimney' in p.locator('.pin-reading').inner_text()
            assert p.locator('#scene-frame').evaluate("""f=>{
                const b=document.querySelector('#sheetBody').getBoundingClientRect(), r=f.getBoundingClientRect();
                return r.top>=b.top-1 && r.bottom<=b.bottom+1;
            }""")
            shot(p,'up-close-landscape')
    p.click('#big-scene')
    assert p.is_visible('.pin-reading')
    p.click('[data-show="0"]')
    assert not p.is_visible('.pin-reading')
    assert not p.locator('.scene-pin').first.is_visible()
    p.click('#big-scene')
    p.click('#pin-toggle')
    click(p,'switch-scene')
    assert fragment(p)['scene']!='inn'
    p.select_option('#pick-scene',value='shutters')
    visible()
    p.click('[data-show="100"]')
    click(p,'scene-map')
    draw(p,2025)
    args=fragment(p)
    assert args['place']=='showcase' and 'compare' not in args and 'scene' not in args,args
    p.goto(base+'#scene=bad-link&place=bridge&mode=2d')
    draw(p)
    assert not p.locator('dialog').is_visible()
    print(f"{len(frames)} comparisons passed, including keyboard, navigation, original links and sharing",flush=True)

with address() as base,sync_playwright() as api:
    browser=api.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium'),
                                args=['--enable-unsafe-swiftshader','--disable-dev-shm-usage'])
    for suite in ['core','registration','clues','flat','small','direct','failure','classroom','showcase','green','gallery','scenes']:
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
