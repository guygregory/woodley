"""Build the projector / duplex edition. Needs ReportLab, Pillow and CairoSVG.

On Debian install fonts-open-sans and fonts-dejavu-core or set the two font
directories below. All evidence and text comes from the local research pack.
"""

from io import BytesIO
from pathlib import Path
import os

import cairosvg
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from pack import ROOT, data, related_views

SANS = Path(os.getenv('OPEN_SANS', '/usr/share/fonts/truetype/open-sans'))
SERIF = Path(os.getenv('DEJAVU', '/usr/share/fonts/truetype/dejavu'))
for name, f in [('Reg', SANS/'OpenSans-Regular.ttf'), ('Bold', SANS/'OpenSans-Bold.ttf'),
                ('Black', SANS/'OpenSans-ExtraBold.ttf'), ('Serif', SERIF/'DejaVuSerif-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(f)))

assets = {a['id']: a for kind in ['maps', 'photos'] for a in data(kind)}
sources = {s['id']: s for s in data('sources')}
places = {p['id']: p for p in data('places')['places']}
cards = data('evidence')
views = related_views(cards)
ids = {c['id']: c['number'] for c in cards}
trails = data('trails')
repo = 'https://github.com/guygregory/woodley/blob/main/research/'
nls = 'https://maps.nls.uk/'
ccby = 'https://creativecommons.org/licenses/by/4.0/'
W, H = 960, 600
ink, pine, teal = '#103a3a', '#006553', '#145978'
red, yellow = '#ad4024', '#ffbf4d'
paper, white, fog, muted = '#fbf8ef', '#ffffff', '#e6f0e9', '#465e5a'
total = 4 + 2 * len(cards)
pdf = canvas.Canvas(str(ROOT/'classroom'/'woodley.pdf'), pagesize=(W, H), pageCompression=1, invariant=1)
pdf.setTitle('Woodley through time | Picture detectives')
pdf.setAuthor('Woodley history map')
pdf.setSubject(f'KS1 local history • {len(cards)} picture pairs, teacher notes and links to records')
pdf.setCreator('Woodley history map | research/tools/make_pdf.py')
width = pdfmetrics.stringWidth


def box(x, y, w, h, fill, radius=0):
    pdf.setFillColor(HexColor(fill))
    pdf.roundRect(x, H-y-h, w, h, radius, stroke=0, fill=1)


def text(x, y, s, size=14, font='Reg', color=ink, align='left', maxwidth=None):
    ln = width(s, font, size)
    if maxwidth is not None and ln > maxwidth + .1:
        raise ValueError((s, ln, maxwidth))
    if align == 'right':
        x -= ln
    elif align == 'center':
        x -= ln/2
    if x < 0 or x+ln > W+.1 or y >= H:
        raise ValueError((x, y, s))
    pdf.setFillColor(HexColor(color))
    pdf.setFont(font, size)
    pdf.drawString(x, H-y, s)
    return ln


def wrap(s, w, font, size):
    lines = []
    for paragraph in s.split('\n'):
        run = ''
        for word in paragraph.split():
            nxt = (run+' '+word).strip()
            if run and width(nxt, font, size)>w:
                lines.append(run)
                run = word
            else:
                run = nxt
        lines.append(run)
    return lines


def body(x, top, w, s, size=15, leading=20, font='Reg', color=ink, limit=5):
    lines = wrap(s, w, font, size)
    if len(lines)>limit:
        raise ValueError((s, len(lines), limit))
    for i, ln in enumerate(lines):
        text(x, top+size+i*leading, ln, size, font, color, maxwidth=w)
    return top + leading*len(lines)


def link(x, y, w, h, to, label=''):
    bounds = (x, H-y-h, x+w, H-y)
    if to.startswith('https://'):
        pdf.linkURL(to, bounds, relative=0, thickness=0)
    else:
        pdf.linkRect(label or to, to, bounds, relative=0, thickness=0)


def badge(x,y,n,fill=pine,color=white,r=15):
    pdf.setFillColor(HexColor(fill))
    pdf.circle(x,H-y,r,stroke=0,fill=1)
    text(x,y+.34*r,str(n),.88*r,'Black',color,'center')


def image(pic,x,y,w,h):
    im=pic if isinstance(pic, ImageReader) else ImageReader(str(ROOT/pic))
    iw,ih=im.getSize()
    scale=min(w/iw,h/ih)
    a,b=iw*scale,ih*scale
    pdf.drawImage(im, x+(w-a)/2,H-y-b-(h-b)/2,a,b,mask='auto')


def start(dest,heading,level=0,bg=paper):
    box(0,0,W,H,bg)
    pdf.bookmarkPage(dest)
    pdf.addOutlineEntry(heading, dest, level=level, closed=False)


def finish():
    pdf.showPage()


def tab(x,y,w,s,to,fill=ink,color=white,h=32):
    box(x,y,w,h,fill,8)
    text(x+w/2,y+h/2+4,s,12,'Bold',color,'center',w-8)
    link(x,y,w,h,to,s)


def nav(cur,stage=None):
    bg=ink
    box(0,550,W,50,bg)
    text(22,581,'WOODLEY   /   PICTURE DETECTIVES',11,'Black',white)
    if stage:
        tab(296,559,115,'Places','map',pine)
        tab(420,559,115,'Trails','trails',pine)
        tab(544,559,115,'Index','index',pine)
        tab(668,559,170,stage[0],stage[1],yellow,ink)
    text(936,581,f'{cur}  /  {total}',12,'Bold',white,'right')


def header(left,right,col=ink):
    box(0,0,W,46,col)
    text(24,30,left,15,'Bold',white,maxwidth=590)
    text(935,30,right,13,'Bold',white,'right',300)


def credit(panel,x,y,w):
    src=sources[panel['source']]
    code=panel['source']
    if panel['kind']=='text':
        msg=code+' · '+src['by']+' · '+panel['style']
        rights=''
    else:
        item=assets[panel['asset']]
        owner='Ordnance Survey · NLS · crop' if panel['kind']=='map' else item['credit']
        msg=code+' · '+owner
        rights=item['license']
    labelw=width(rights,'Bold',9)
    wt=text(x,y,msg,9,'Reg',muted,maxwidth=w-labelw-10)
    link(x,y-12,wt+1,16,src['url'])
    if rights:
        text(x+w,y,rights,9,'Bold',pine,'right')
        link(x+w-labelw-1,y-12,labelw+2,16,item['license_url'])


def display(p,x,y,w,h,large):
    if p.get('model') and large:
        box(x,y,w,h,'#f6ead0',7)
        text(x+w/2,y+17,p['style'].upper(),10,'Bold',pine,'center')
        text(x+w/2,y+41,p['text'],17,'Serif',ink,'center',w-12)
        view = ROOT.parent / 'map' / 'assets' / (p['model'] + '.webp')
        image(view,x,y+47,w,h-68)
        text(x+w/2,y+h-6,str(p['model_year'])+'   /   3D reconstruction · estimated details',11,'Bold',pine,'center')
        link(x,y,w,46,sources[p['source']]['url']+('#page='+str(p['page']) if p.get('page') else ''))
        link(x,y+47,w,h-47,'https://woodley.guygregory.com/#pair='+p.get('model_pair',p['model'])+'&year='+str(p['model_year']))
        return
    if p['kind']!='text':
        box(x,y,w,h,'#f2eddf' if p['kind']=='map' else '#1c3939',7)
        image(assets[p['asset']]['file'],x,y,w,h)
    else:
        box(x,y,w,h,'#f6ead0',7)
        for ly in range(int(y+15),int(y+h-8),31 if large else 16):
            box(x+7,ly,w-14,.4,'#d6cbb4')
        s=26 if large else 12
        lines=wrap(p['text'],w-32,'Serif',s)
        step=s*1.36
        mid=y+h/2
        if large:
            text(x+w/2,mid-len(lines)*step/2-16,p['style'].upper(),11,'Bold',pine,'center',w-20)
        for j,ln in enumerate(lines):
            text(x+w/2,mid+(j-.5*(len(lines)-1))*step+s*.37,ln,s,'Serif',ink,'center',w-20)
    if large:
        link(x,y,w,h,sources[p['source']]['url'])


def cover():
    start('cover','Woodley through time',bg=ink)
    box(35,34,238,34,yellow,8)
    text(154,56,'KEY STAGE 1    /    AGES 5–7',13,'Black',ink,'center')
    text(37,145,'Woodley',55,'Serif',white)
    text(37,208,'through time',50,'Serif',white)
    text(40,253,'Picture detectives',25,'Bold',yellow)
    body(40,290,418,'What can a farm name, two courtyards and a flooded garden tell us about a town?',20,29,'Reg',white)
    text(40,430,f'{len(cards)} pairs   /   {len(places)} places   /   {len(trails)} short trails',16,'Bold','#c2ead8')
    tab(40,462,157,'Start at the map','map',yellow,ink,40)
    tab(208,462,110,'Pick a trail','trails',pine,white,40)
    tab(329,462,110,'Index','index',pine,white,40)
    text(40,558,'BERKSHIRE     /     TEACHER-LED LOCAL HISTORY     /     2027 EDITION',10,'Bold',white)
    for i,(item,label) in enumerate([('road-clue-1965','A new road  ·  1965'),('tables-2007','A garden in July  ·  2007')]):
        m=assets[item]
        y=28+i*268
        box(494,y,430,254,white,14)
        image(m['file'],505,y+10,408,193)
        text(510,y+221,label,13,'Bold',ink)
        credit({'kind':m['kind'],'source':m['source'],'asset':item},510,y+240,396)
        link(503,y+5,411,206,m['original'])
    text(709,582,'Map reproduced with the permission of the National Library of Scotland',9,'Reg',white,'center')
    link(500,566,420,24,nls)
    finish()


def map_page():
    start('map','Choose a place')
    header('Choose a place','01   /   LOCATOR')
    raw=cairosvg.svg2png(url=str(ROOT/'assets'/'locator.svg'),output_width=1498,output_height=1806)
    image(ImageReader(BytesIO(raw)),24,62,391,472)
    text(448,85,'Where shall we start?',26,'Serif')
    text(448,113,'Select a place to open a picture pair.',14)
    for i,p in enumerate(places.values()):
        y=129+i*40.4
        ns=[c['number'] for c in cards if c['place']==p['id']]
        fill=[ink,ink,teal,pine,pine,teal,red,red,red,red][i]
        box(443,y,491,32,white,9)
        badge(463,y+16,i+1,fill,r=13)
        text(488,y+21,p['name'],13.5,'Bold')
        runs=[]
        for n in ns:
            if runs and runs[-1][-1]+1==n:
                runs[-1].append(n)
            else:
                runs.append([n])
        nstr=', '.join(f'{g[0]:02}' if len(g)==1 else f'{g[0]:02}–{g[-1]:02}' for g in runs)
        text(915,y+21,nstr,13,'Bold',pine,'right')
        link(443,y,491,32,'q'+str(ns[-1] if p['id']=='showcase' else ns[0]),p['name'])
    text(220,545,'© OpenStreetMap contributors · ODbL 1.0 · approximate positions',9,'Reg',muted,'center')
    link(27,530,390,19,'https://www.openstreetmap.org/copyright')
    nav(2,('How to teach','trails'))
    finish()


def trails_page():
    start('trails','Short trails and teaching guide')
    header('Eight short trails','02   /   FOR THE TEACHER')
    text(30,84,'Look first. Then turn the page.',26,'Serif')
    body(30,98,900,'Read the question aloud. Give everyone ten quiet seconds to look, then compare clues in pairs. Turn over for a possible answer and the original sources. Select any pair number below to go straight there.',14,20)
    for i,t in enumerate(trails):
        y=139+44*i
        box(28,y,904,41,white,7)
        text(43,y+18,t['name'],13,'Bold',ink,maxwidth=245)
        text(43,y+34,t['time'],10,'Bold',pine)
        body(275,y+4,469,t['finish'],11,15,'Reg',muted,2)
        for j,k in enumerate(t['cards']):
            x=747+j*37
            tab(x,y+6,35,f'{ids[k]:02}','q'+str(ids[k]),pine,white,30)
    body(30,493,900,'Picture dates can differ from print dates. Ask what the evidence leaves out. A blank space can still have a story. Print the question pages alone for pupils or show a pair and its notes on screen. Web links need a connection.',13,18,'Reg',ink,2)
    nav(3,('Find a picture','index'))
    finish()


def index_page():
    start('index','All picture pairs')
    header('Choose a picture pair','03   /   INDEX')
    text(28,79,'Select a title to show the pictures. Use the gold button to turn over.',16,'Bold')
    for i,c in enumerate(cards):
        rows=(len(cards)+1)//2
        x=26+(i//rows)*461
        step=420/rows
        height=min(31,step-2)
        y=94+(i%rows)*step
        ty=y+height/2+4.2
        n=c['number']
        box(x,y,446,height,white,5)
        text(x+10,ty,f'{n:02}',12,'Black',pine)
        text(x+40,ty,c['name'],13,'Bold',maxwidth=306)
        text(x+434,ty,f'pp. {2*n+3}-{2*n+4}',11,'Bold',muted,'right')
        link(x,y,446,height,'q'+str(n),c['name'])
    text(27,534,'Teacher notes include live links. Select the full research register for the complete references and rights notes.',12,'Reg',ink)
    text(928,534,'Research register',12,'Bold',pine,'right')
    link(784,514,150,30,repo+'sources.md')
    nav(4,('First pair','q1'))
    finish()


def question(c):
    n=c['number']
    start('q'+str(n),f'{n:02} · '+c['name'])
    place=places[c['place']]
    header(str(place['number'])+'   /   '+place['name'],f'PICTURE PAIR    {n:02}   /   {len(cards)}')
    text(W/2,98,c['question'],31,'Black',ink,'center',905)
    for i,p in enumerate(c['panels']):
        x=22+i*465
        box(x,120,451,336,white,12)
        badge(x+26,144,'AB'[i],pine if not i else red,r=16)
        text(x+54,151,p['label'],18,'Bold')
        display(p,x+8,169,435,278,True)
        credit(p,x+4,473,443)
    text(W/2,510,c['help'],17,'Bold',ink,'center',918)
    if any(p.get('model') for p in c['panels']):
        note = ('Ordnance Survey extract reproduced with the permission of the National Library of Scotland. Select the map, words or 3D view to open each one.'
                if any(p['kind']=='map' for p in c['panels']) else
                'Read the original words above each model. Select the words for the source or the picture to visit the same spot on the map.')
        text(W/2,527,note,10,'Reg',muted,'center')
        text(W/2,541,'Model terrain and context · © OpenStreetMap contributors · ODbL · © Environment Agency copyright and/or database right 2025. All rights reserved.',9,'Reg',muted,'center')
        link(128,531,700,14,'https://github.com/guygregory/woodley/blob/main/map/NOTICE.md')
    elif any(p['kind']=='map' for p in c['panels']):
        text(W/2,537,'Ordnance Survey extracts. Reproduced with the permission of the National Library of Scotland. Select a picture to open the original.',10,'Reg',muted,'center')
        link(W/2-202,523,297,20,nls)
    else:
        text(W/2,537,'Select a picture or a word card to open its source. The next page has the teacher notes.',10,'Reg',muted,'center')
    nav(2*n+3,('Reveal and sources','a'+str(n)))
    finish()


def answer(c):
    n=c['number']
    start('a'+str(n),f'Notes · {c["name"]}',1)
    header(places[c['place']]['name'],f'TEACHER    /    PAIR {n:02}',pine)
    box(24,63,911,155,fog,14)
    text(44,87,'READ ALOUD',11,'Black',pine)
    body(44,96,555,c['reveal'],18,24,'Bold',ink,3)
    body(44,169,550,c['follow_up'],14,19,'Bold',pine,2)
    for i,p in enumerate(c['panels']):
        display(p,614+154*i,81,143,107,False)
    text(764,205,'Return to A and B',11,'Bold',pine,'center')
    link(604,69,326,146,'q'+str(n))
    body(30,234,898,c['teacher_note'],14,20,'Reg',ink,3)
    text(31,306,'OPEN THE RECORDS ONLINE',11,'Black',pine)
    text(930,306,'Check each page before projecting. Some records are catalogue descriptions.',11,'Reg',muted,'right')
    pitch=min(60,174/len(c['originals']))
    for i,l in enumerate(c['originals']):
        s=sources[l['source']]
        url=s[l['target']]+('#page='+str(l['page']) if l['page'] else '')
        y=313+pitch*i
        box(26,y,908,pitch-3,white,7)
        text(40,y+16,l['source']+'   /   '+l['label'],13,'Bold',pine,maxwidth=451)
        text(919,y+16,s['kind']+'  ·  '+s['date'],10,'Reg',muted,'right',414)
        body(40,y+20,879,l['cue'],11.5,14,'Reg',ink,1 if pitch<50 else 2)
        link(26,y,908,pitch-3,url)
    # Keep every reference visible and clickable even for the site
    # studies with several dozen sources. Avoid overlapping link boxes.
    text(30,511,'Full references',11,'Bold',pine)
    rows=1 if len(c['sources'])<=17 else 2
    per_row=(len(c['sources'])+rows-1)//rows
    step=min(42,674/per_row)
    for idx,code in enumerate(c['sources']):
        y=511+(idx//per_row-.5*(rows-1))*17
        x=138+step*(idx%per_row)
        wt=text(x,y,code,11,'Bold',teal,maxwidth=step-3)
        link(x-2,y-12,wt+4,16,repo+'sources.md#'+code.lower())
    text(930,511,'Place history',11,'Bold',pine,'right')
    link(825,497,110,20,repo+places[c['place']]['chapter'])
    text(30,538,'Credits on the picture page. Linked records keep their own rights.',10,'Reg',muted,maxwidth=336)
    matches=views[c['id']]
    x=935-147*len(matches)
    text(x-17,538,'Online models include estimates',10.5,'Bold',pine,'right',211)
    for idx,view in enumerate(matches):
        title='3D   ·   '+' / '.join(map(str,view['years']))
        tab(x+idx*147,525,142,title,'https://woodley.guygregory.com/#scene='+view['id'],pine,white,21)
    nav(2*n+4,('Next picture','q'+str(n+1)) if n<len(cards) else ('Finish at the map','map'))
    finish()


def shape_cards():
    """A4 teacher key and a separate low-ink sheet to cut up in groups."""
    from reportlab.lib.pagesizes import A4
    global W, H, pdf
    W, H = A4
    pdf = canvas.Canvas(str(ROOT/'classroom'/'shapes.pdf'), pagesize=A4, pageCompression=1, invariant=1)
    t = next(t for t in trails if t['id']=='shapes')
    pdf.setTitle('Woodley through time | '+t['name'])
    pdf.setAuthor('Woodley history map')
    pdf.setSubject('A local history trail for ages 5 to 7 and four sets of sequencing cards')
    pdf.setCreator('Woodley history map | research/tools/make_pdf.py')
    web = 'https://woodley.guygregory.com/'
    base = web+'#trail=shapes&step='

    start('shapes','Teacher guide',bg=white)
    text(30,39,'WOODLEY THROUGH TIME     /     SHOWCASE ROUNDABOUT',9,'Black',pine)
    text(W-30,39,'AGES 5–7    /    8 MIN',9,'Black',pine,'right')
    text(30,81,t['name'],29,'Serif')
    body(30,96,W-60,'Cut up page 2. Give each group a row of three mixed cards. Ask the children to hold up a shape when they spot its clue. Keep the dates on this sheet for the adult.',11,16,limit=3)
    tab(30,147,166,'Start the map trail',base+'1&pictures=on',pine)
    tab(205,147,158,'Go to the cut-outs','cut',ink)
    tab(372,147,W-402,'Open picture 17',web+'research/classroom/woodley.pdf#page=37',fog,ink)
    views = ROOT.parent/'map'/'assets'
    rows = [
        ('Circle', 'By 1974', assets['roundabout-1974']['file'], '1974 revision · OS map extract',
         'Can you trace the big circle?',
         'The road bends round a roundabout. The 1974 map shows it. What else is there before the cinema arrives?',
         [('M17','1974 map'),('M16','Earlier map')]),
        ('Triangle', '1996', views/'cinema.webp', '1996 model · estimated details',
         'Can you find a point above the doors?',
         'Look up from the cinema sign. Follow the glass roof to the tip. The opening advert names Friday 15 November 1996.',
         [('T24','Advert'),('T28','Entrance photo')]),
        ('Arrow', '2026', views/'five-guys.webp', '2027 model · evidence to Dec 2026',
         'Which way would you send the cars?',
         'Point your arrow from the red bar to the windows. A January photo shows an arrow on a sign. Five Guys opened on 26 January 2026.',
         [('T39','Site plan'),('T50','January photo')])]
    for i,(shape,year,pic,caption,prompt,answer,docs) in enumerate(rows):
        top=201+143*i
        box(30,top-9,W-60,1,'#c4d1ca')
        image(pic,30,top+1,191,107)
        text(30,top+122,caption,9,'Bold',muted,maxwidth=194)
        link(30,top,191,126,base+str(i+1)+'&pictures=on')
        text(238,top+15,shape+'    /    '+year,13,'Black',pine)
        text(238,top+39,prompt,12,'Bold',ink,maxwidth=W-268)
        body(238,top+46,W-268,answer,10.5,14.2,limit=4)
        for j,(code,title) in enumerate(docs):
            x=238+144*j
            label=code+'  '+title
            n=text(x,top+121,label,10,'Bold',teal,maxwidth=138)
            box(x,top+123,n,.65,teal)
            link(x,top+106,n+2,22,sources[code]['other_url' if code=='T50' else 'url'])
    box(30,632,W-60,77,fog,9)
    text(44,657,'Which came first? Which picture helped you decide?',14,'Serif',maxwidth=W-88)
    body(44,666,W-88,'Mix up the cards, then place them in time order. Ask one child to tell the story while another points to a clue. Finish by swapping the jobs.',10.5,14,limit=2)
    body(30,721,W-60,'Check outside links before showing them, especially the cinema advert. For a lesson without internet, use the downloaded picture pack on pages 37, 55 and 57.',10,14,'Bold',muted,2)
    text(30,770,'Ordnance Survey. Reproduced with the permission of the National Library of Scotland. Crop · CC BY 4.0',9,'Reg',muted,maxwidth=W-60)
    link(30,759,W-120,15,sources['M17']['url'])
    link(W-90,759,60,15,ccby)
    text(30,785,'3D views © OpenStreetMap contributors · © Environment Agency 2025 · Model notes and licences',9,'Reg',muted,maxwidth=W-60)
    link(30,774,W-60,15,repo.replace('research/','map/NOTICE.md'))
    text(30,808,'woodley.guygregory.com',10,'Bold',pine)
    link(30,793,156,20,base+'1&pictures=on')
    text(W-30,808,'TEACHER SHEET     /     1',9,'Black',pine,'right')
    finish()

    start('cut','Four sets of shape cards',bg=white)
    text(30,38,'WOODLEY THROUGH TIME     /     SHAPE CARDS',9,'Black',ink)
    text(W-30,38,'CUT-OUTS     /     2',9,'Black',ink,'right')
    text(30,66,'Cut along the dotted lines. Give each group one row.',12,'Bold',ink)
    width, height=(W-60)/3, (H-117)/4
    pdf.setStrokeColor(HexColor('#687a75'))
    pdf.setLineWidth(.8)
    pdf.setDash([3,3])
    for n in range(4):
        x=30+n*width
        pdf.line(x,32,x,H-85)
    for n in range(5):
        y=H-85-n*height
        pdf.line(30,y,W-30,y)
    pdf.setDash([])
    pdf.setLineJoin(1)
    pdf.setLineWidth(5)
    pdf.setStrokeColor(HexColor('#182828'))
    for r,order in enumerate(['ACT','TAC','ATC','TCA']):
        for j,k in enumerate(order):
            x=30+width*(j+.5)
            y=H-85-height*(r+.5)+13
            if k=='C':
                pdf.circle(x,y,41,stroke=1,fill=0)
            else:
                pts=([(-48,-35),(0,44),(48,-35)] if k=='T' else
                     [(-16,-42),(16,-42),(16,4),(42,4),(0,46),(-42,4),(-16,4)])
                path=pdf.beginPath()
                path.moveTo(x+pts[0][0],y+pts[0][1])
                for dx,dy in pts[1:]:
                    path.lineTo(x+dx,y+dy)
                path.close()
                pdf.drawPath(path,stroke=1,fill=0)
            text(x,H-y+72,{'A':'arrow','C':'circle','T':'triangle'}[k],15,'Bold',ink,'center')
    finish()
    pdf.save()



if __name__=='__main__':
    cover()
    map_page()
    trails_page()
    index_page()
    for card in cards:
        question(card)
        answer(card)
    pdf.save()
    shape_cards()
