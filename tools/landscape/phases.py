"""Cartographic generalisations for *background* scenery.

Values are first display years, often the first convenient map revision. They
are not assertions of construction or adoption. See models/evidence.md.
Named sites, former street alignments and temporary layers are separate.
"""

OLD = {'Loddon Bridge Road','Crockhamwell Road','Colemansmoor Road','Colemansmoor Lane',
       'Headley Road','Headley Road East','Church Road','Butts Hill Road','Reading Road',
       'Wokingham Road','Sandford Lane','Pitford Road','Davis Street','Hurst Road',
       'Robin Hood Lane','Tippings Lane','Warren Road','London Road','Shepherds Hill',
       'Arbor Lane','Mill Lane','Colemans Moor Road','Duffield Road','Pound Lane'}
WEST = {'Austin Road','Hearn Road','Coppice Road','Sycamore Close',
        'Munro Avenue','Coppice Road','Dundela Close','Hudson Road','Burns Close',
        'Tennyson Road','Kipling Close','Shelley Close','Keats Road','Keats Close',
        'Nightingale Road','Kingfisher Drive','Southlake Crescent','Linden Road',
        'Fairwater Drive','Campbell Road','Malone Road','Antrim Road','Dunbar Drive',
        'Portrush Close','Arne Close','Fosters Lane','Redwood Avenue','Gainsborough Close'}
VINTAGE = {'Windermere Close':1965,'Coniston Close':1965,'Coppice Road':1959,
           'Munro Avenue':1965,'Eastwood Road':1965,'Keswick Gardens':1965,
           'Tiggell Close':1965,'Southlake Crescent':1959,'Nightingale Road':1965,
           'Fairwater Drive':1965,'Burns Close':1965,'Kingfisher Drive':1959,
           'Little Horse Close':1965,'Silver Fox Crescent':1959,'Hearn Road':1959,
           'Martin Close':1965,'Sylvan Close':1965,'Osborne Road':1967,
           'Fosters Lane':1871,'Beechwood Avenue':1959,
           'Norton Road':1950,'Clivedale Road':1965,'Lismore Close':1965,'Haddon Drive':1959,
           'The Crescent':1967,'Lytham Road':1974,
           'Bader Way':1995,'The Bader Way':1995,'Wharfedale Road':1987,
           'Lower Earley Way North':1974,'Showcase Roundabout':1974,
           'Woodlands Avenue':1965,'Elm Drive':1967,'Fitzroy Crescent':1967,
           'Rivermead Road':1967,'Addington Gardens':2014,'Vauxhall Drive':1967,
           'The Ridgeway':1959,'Drovers Way':1959,'Hatch Farm Way':2018,
           'Woodley Green':1932,'Lunds Farm Road':1967,'Loddon Gardens':1932}

def neighbourhood(x,y):
    if y < -300:
        if 520<x<1420 and y> -850:
            if y < -.30*x-300 and x>905: return 1967 if y< -610 else 1995
            if x < 1150: return 1997
            return 1987
        if x<135 and -900<y<-440: return 1959
        if y<-490 and x<940: return 1986
        if x>1350: return 1987 if y>-.57*x+175 else 1967
        return 1959
    if x>965 and y>990: return 1995 if x<1780 else 1987
    if x>1230: return 1979 if y<890 else 1995
    if x>930 and y<965: return 1968 if x<1140 else 1979
    if 725<x<884 and 802<y<863: return 2014
    if 860<x<930 and 772<y<842: return 2014
    if x>720 and y>1000: return 1959 if x<939 else 1987
    if x>710 and 410<y<=1000: return 1967
    if x>716 and -45<y<410: return 1959 if y>245 else 1967
    if x>575 and y<1040: return 1959
    if y>1330: return 1966
    if x<0 and y>980: return 1966
    if y>990: return 1966
    if x>160 and 205<y<490: return 1959
    if x>260 and 490<=y<630: return 1959
    return 1965 if y<170 else 1967

def way(i,t,x,y):
    name=t.get('name','')
    hw=t.get('highway','')
    if t.get('railway')=='rail': return 1849
    if t.get('railway')=='platform': return 1986
    if hw=='construction': return 3000
    if hw in ('path','footway','steps','cycleway','bridleway','service','track'):
        if 702<x<930 and 669<y<810: return 2014
        if 492<x<578 and -492<y< -401: return 1974
        if 580<x<775 and -550<y< -350: return 1997
        if 850<x<1180 and -510<y< -350: return 2015
        if x>810 and -350<y<20 or x>1330 and y<880: return 1995
        if 40<x<328 and 1010<y<1360: return 1987
        if 695<x<840 and -40<y<240: return 1974
        return max(neighbourhood(x,y),1967)
    if hw=='motorway': return 1973
    if hw=='motorway_link' or hw in ('primary_link','trunk_link'):
        return 1973 if i in (153237955,153237961,153237963,224543235,224543237,224543238) else 1995
    if t.get('ref')=='A3290':
        if i in (32880819,32880822,32880823,85444279,66789138):return 1974
        if 710<x<845 and y< -390: return 1974
        return 1995
    if name in ('Reading Road','Wokingham Road') and 650<x<885: return 1974
    if name=='Crockhamwell Road' and hw=='residential':return 1967
    if name=='Rivermead Road':return 1965 if i==31671357 else 1974
    if name in OLD: return 1820
    if name in VINTAGE: return VINTAGE[name]
    if 880<x<1660 and -455<y<32:return 1995
    if name in WEST and x< -50: return 1967
    return neighbourhood(x,y)

def built(i,t,x,y,near,angle):
    # Purpose-built models take the place of a rectangular approximation.
    if i in {-1243646,82884460,82884482,80119763,80119872,79872131,79860261,
             -1201385,79860265} or (562<x<583 and 446<y<478):return None
    if 70<x<204 and 1060<y<1306:return None
    if 320<x<375 and 1370<y<1405:return None
    if i==82468795:return None
    if 742<x<843 and 803<y<865 or 848<x<878 and 783<y<850:return 2014
    if 698<x<840 and -70<y<243:
        if x<706 and y>0:return 1959
        if x<721 and y<20:return 1959
        if x>809 and y>69 and near=='Colemansmoor Road':return 1967
        if x>759 and y<0:return 1965
        if x<765 and y<0:return 1974
        if y<130 and x>(776 if y<90 else 767):return 1967
        if x>749 and y>146 and y<215:return 1974
        return 1974
    if 480<x<620 and -485<y< -385:return 1932
    if 650<x<709 and y>825 and y<940:return 1959
    if 842<x<1000 and -50<y<117:return 1967
    if 589<x<684 and 782<y<860 and x<655:return 1959
    if 713<x<838 and 863<y<944:return 1967
    if 859<x<985 and 117<y<374 and x>903:return 1967
    if near in VINTAGE and near not in ('Norton Road','Rivermead Road','Loddon Gardens'):return VINTAGE[near]
    if 952<x<1140 and -470<y< -260:return 1995
    if x>960 and -585<y< -430 and t.get('building')=='train_station':return 1986
    if near=='Woodlands Avenue':return 1965
    if near=='Loddon Bridge Road' or (564<x<685 and 120<y<545):
        if 560<y<970:
            if x<658:return 1932 if y>925 else 1959
            return 1959 if not 735<y<794 else 1974
        if -150<y<446:return 1932
        if y< -150:return 1959
    if near=='Crockhamwell Road' and y>1020:return 1932
    if near=='Crockhamwell Road' and x<250:return 1967
    if near in ('Crockhamwell Road','Colemansmoor Lane') and y<694:return 1932 if x>465 else 1959
    if near=='Colemansmoor Road':
        if y< -40:return 1959
        if x<994:return 1932 if x>890 else 1959
    if near in ('Headley Road','Headley Road East','Church Road') and x<735:
        return 1932 if x<468 else 1959
    if near in ('Wokingham Road','Reading Road'):return 1932 if x<435 else 1967
    if 49<x<343 and 1040<y<1350: return 1959 if x>210 and y<1170 else 1987
    return VINTAGE.get(near,neighbourhood(x,y))
