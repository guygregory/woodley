"""The Blender ↔ atlas placement manifest. Angle in degrees east of the X axis.

Keep the position of the principal objects in one place, with start inclusive,
end exclusive. The optional 'fixed' field is a level above the 35 m datum.
The absolute grid can be recovered even for objects without an OSM counterpart.
"""
import rivermead as R
import landmarks as L
import centre as C
import gardens as G
import transport as T
import streets as H
from functools import partial

def collection(create):
    def entry(place,name,fn,x,y,angle,start=1820,end=None,refs='',seen=(),fixed=None):
        create(place,name,fn,x,y,angle,start,end,refs.split(),list(seen),fixed)
    def school(name,fn,x=784,y=778,angle=1.1,start=1939,end=None,refs='M10 M13 S12 S01 S02',seen=(1959,1967,2026),fixed=None):
        entry('school',name,fn,x,y,angle,start,end,refs,seen,fixed)
    school('SeniorSchool',R.school)
    school('SouthExtensions',R.school_later,start=2019,refs='S02 S12',seen=(2019,2026))
    school('EastAnnexe',R.annexe,855,804,start=1959,end=2012,refs='M10 M13',seen=(1959,1967))
    school('EastBlock',R.portable,858,788,start=1967,end=2012,refs='M13',seen=(1967,))
    school('TwoCourts',R.tennis,885.3,798.5,start=1959,end=2012,refs='M10 M13 S10',seen=(1959,1967))
    # M10/M13. Two short footprints precede the long western ranges.
    school('WestBlock',partial(R.west_hut,length=9.0,depth=5.3),733.3,750.9,91.5,start=1959,end=2014,refs='M10 M13',seen=(1959,1967))
    school('WestStore',partial(R.west_hut,length=9.5,depth=6.2),735.9,740.7,91.5,start=1959,end=2014,refs='M10 M13',seen=(1959,1967))
    school('WestRange',R.west_hut,735.4,718.8,88.1,start=1967,end=2014,refs='M13 S35 S37',seen=(1967,))
    school('WestEnd',partial(R.west_hut,length=26.7,depth=6.7),734.2,689.4,87.9,start=1967,end=2014,refs='M13 S35 S37',seen=(1967,))
    school('AddingtonNorth',R.annexe,780,844,start=1974,end=2012,refs='S03 S32 S38 S40',seen=())
    school('PoolHall',L.stable,811,835,start=2003,end=2012,refs='S32 S38',seen=())
    school('Chapel',L.chapel,676,963,-89,start=1834,refs='M01 M06 C02 P15 L10',seen=(1871,1872,1898,1932,1959,1967,2004))
    school('LanesFarm',L.farm,625,816,91,start=1871,end=1950,refs='M01 M06 A19',seen=(1871,1872,1898,1932,1938))
    school('LanesBarn',L.barn,611,837,-4,start=1871,end=1950,refs='M01 M06 A19',seen=(1932,1938))
    entry('road','RivermeadFarm',L.farm,734,-14,39,1959,1974,'M08 M11',(1959,1965))
    entry('road','FarmBarn',L.farm_sheds,719.5,-3,42,1959,1974,'M08 M11',(1959,1965))
    entry('road','BuildersYard',L.yard,779,169,-27,1959,1974,'M09 M12 R02',(1959,1967))
    entry('road','Windpump',L.windpump,751,14,19,1932,1959,'M05',())
    entry('bridge','Turnpike',T.old_bridge,552,-473,-32,1820,1918,'E05 B07',(),2.46)
    entry('bridge','FirstWidening',lambda b:T.bridge(b,9.6,False),552,-473,-32,1918,1938,'B07 B08',(),2.55)
    entry('bridge','LoddonBridge',T.bridge,552,-473,-32,1938,None,'B08 M08 P01 M22',(1959,1965,1974,2007,2015),2.55)
    entry('bridge','BrickRailwayArch',T.rail_arch,634,-360,-16,1849,None,'E05 M01 M08 P02',(1871,1872,1959,1974,2015),2.52)
    # M05 labels the enclosure. The later lots give counts, not a
    # survey of each facility. Attribute the inventory separately.
    entry('bridge','GardenCourt',G.grass_court,585,-651,11,1932,1959,'M05 B13 B14',(1932,))
    entry('bridge','SouthCourt',G.grass_court,593,-691,11,1939,1959,'B13 B14',())
    entry('bridge','TeaRooms',G.tea_rooms,633,-551,-24,1939,1959,'M05 B13 M16',())
    entry('bridge','DanceHall',G.dance_hall,592,-596,51,1939,1959,'B13 B14 M05 M16',())
    entry('bridge','Cubicles',G.cubicles,616,-667,-79,1942,1959,'B14',())
    entry('george','TheGeorge',L.george,539.1,-441.5,-31,1820,None,'B01 M08 P04',(1871,1872,1898,1932,1959,1967,2016))
    entry('george','Stable',L.stable,541,-419,-31,1898,None,'B01 M08 M22',(1959,))
    entry('george','RiversideTables',L.george_rear,539.1,-441.5,-31,1959,None,'B01 P03 P04',(2007,2016))
    entry('george','BoatHouse',L.boathouse,563,-398,56,1871,1974,'M01 M05 M08',())
    entry('george','RowingBoat',L.boat,576,-417,60,1932,1959,'M05',(),2.53)
    entry('companions','GoodCompanions',L.companions,575,458,78,1956,None,'M09 M12 B23 B25',(1959,1967))
    entry('companions','Parasols',L.garden,575,458,78,2014,None,'B25',())
    entry('companions','RedTelephone',L.phone,585.4,431.9,78,1959,1987,'M09 M12',(1959,1967))
    entry('triangle','TriangleStation',T.station,1089,-537,-27.2,1986,None,'T12 T13 P18 M22',(2005,),8.51)
    entry('precinct','Chequers',L.farm,151,1266,-76,1871,1965,'M01 M19 M20',(1871,1872,1932,1959))
    entry('precinct','StJohnBosco',C.old_church,65,1280,-75,1948,1967,'C02 M19 M20',(1959,1966))
    entry('precinct','OldHall',C.coronation,67,1252,-75,1959,1967,'C02 M19 M20',(1959,1966))
    for name,x,y,a,w,d,n,arc,start in [
        ('EastChequers',158,1265,-76,48,21,8,False,1965),
        ('PrintRow',174,1201,-84,57,24,9,False,1965),
        ('WestCorner',103,1270,104,66,20,10,False,1974),
        ('WestArcade',116,1201,97,79,19,9,True,1974),
        ('SouthArcade',111,1117,78,89,26,13,True,1974),
        ('SouthParade',161,1141,-102,56,21,8,False,1974)]:
        entry('precinct',name,partial(C.parade,length=w,depth=d,bays=n,arcade=arc),x,y,a,start,None,
              'M20 M21 C01 P09 P11 P12',(1966,1974) if start==1965 else (1974,2007,2025))
    entry('precinct','Clock',C.clock,139,1167,6,1971,None,'C01 P11 P12',(2022,2025))
    entry('precinct','Market',C.market,137,1181,7,2022,None,'P11',(2022,))
    entry('crockhamwell','RoadsideCottage',C.cottage,112.6,891.8,-65,1871,1967,'M01 M27 C35 C36 L02 L11',())
    entry('library','SwimmingPool',C.former_pool,263.9,1194.6,19,1974,1987,'M21',(1974,))
    entry('library','PrintingWorks',C.works,202.7,1233.1,17.7,1974,1987,'M21',(1974,))
    entry('library','LibraryParade',partial(C.parade,length=26.35,depth=10.8,bays=4,arcade=True),202.1,1230.9,198.7,1987,None,'M22 C12',(2019,2026))
    entry('library','AdviceBuilding',C.advice,236.6,1215.9,17.5,2002,None,'C09 C10 M22',(2026,))
    entry('library','SmallWorkshop',C.workshop,225.8,1196.7,-61.8,1987,None,'M22',(2026,))
    entry('library','MarketStore',partial(C.parade,length=49.2,depth=20.6,bays=6,arcade=False),195.1,1273.6,104.6,1974,None,'M21 M22',(1974,2026))
    entry('library','Library',C.library,257.8,1212.9,17.3,1987,None,'C09 C12 M22',(2019,2026))
    entry('library','RoofPanels',C.solar,257.8,1212.9,17.3,2022,None,'C12 C13',())
    entry('oakwood','OakwoodCentre',C.oakwood,222,1351.6,19,2004,None,'C20 C22 P14 M22',(2025,))
    entry('oakwood','CafeCover',C.pergola,223.1,1335.6,19,2025,None,'C27 C28 C22',(2026,))
    entry('oakwood','CoronationHall',C.coronation,346,1386,-19,1956,None,'C19 P13 M22',(1966,1974,2014))

def kit(create):
    for group,n,f in [
        ('Furniture','Hedge',H.bush),('Furniture','Fence',H.rail),
        ('Furniture','Goal',R.goal),('Furniture','Lamp',H.lamp),('Furniture','Signal',T.signal),
        ('Transport','Pier',T.pier),('Transport','Car',T.vehicle),
        ('Transport','Saloon',lambda b:T.vehicle(b,vintage=True)),
        ('Transport','Wagon',T.wagon),('Transport','Engine',T.engine),
        ('Furniture','Bench',lambda b:L.bench(b,0,0))]:
        create(group,n,f,1)
    for lod in range(3):
        for n in range(8):
            create('Trees',f'Oak{n}_{lod}',partial(H.tree,n=n),lod)
        for t in H.DIM:
            for n in range(1 if t=='shed' else 8):
                create('Houses',f'{t}{n}_{lod}',partial(H.dwelling,ty=t,n=n),lod)
