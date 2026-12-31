"""The Blender ↔ atlas placement manifest. Angle in degrees east of the X axis.

Keep the position of the principal objects in one place, with start inclusive,
end exclusive. The optional 'fixed' field is a level above the 35 m datum.
The absolute grid can be recovered even for objects without an OSM counterpart.
"""
import rivermead as R
import playground as Q
import inn as I
import cinema as V
import fiveguys as F
import roadside as D
from math import radians, cos, sin
import landmarks as L
import centre as C
import gardens as G
import transport as T
import streets as H
import rural as U
from functools import partial

def collection(create):
    def entry(place,name,fn,x,y,angle,start=1820,end=None,refs='',seen=(),fixed=None):
        create(place,name,fn,x,y,angle,start,end,refs.split(),list(seen),fixed)
    def school(name,fn,x=784,y=778,angle=1.1,start=1939,end=None,refs='M10 M13 S12 S01 S02',seen=(1959,1967,2026),fixed=None):
        entry('school',name,fn,x,y,angle,start,end,refs,seen,fixed)
    school('SeniorSchool',R.school)
    school('SouthExtensions',R.school_later,start=2019,refs='S02 S12',seen=(2019,2026))
    # Dates of evidence. The school's aerial views were published in 2025.
    # The newsletter corroborates use but cannot fix dimensions or a build year.
    school('ClimbingNet',Q.frame,796.3,739.5,start=2019,refs='S02 S43 S44 S46',seen=(2019,2025))
    school('YellowBar',Q.bar,790.1,739.8,start=2019,refs='S02 S43 S44 S46',seen=(2019,2025))
    school('MiddleGazebo',Q.gazebo,782.5,749,start=2019,refs='S02 S43 S44',seen=(2019,2025))
    school('PlayTunnels',Q.tunnels,766,737,start=2025,refs='S43 S44 S45 S46',seen=(2025,2026))
    school('TyreSteps',Q.stepping,766.8,731.1,start=2025,refs='S43 S44 S45 S46',seen=(2025,))
    school('PlayTower',Q.tower,776.1,738.1,start=2025,refs='S43 S44 S45 S46',seen=(2025,))
    school('FieldShelter',Q.shelter,796,732.4,start=2025,refs='S43 S44',seen=(2025,))
    school('PlayBoat',Q.boat,743.8,736.4,55,start=2025,refs='S43 S44 S45 S46',seen=(2025,2026))
    school('WestGazebo',Q.gazebo,747.6,748.2,start=2025,refs='S43 S44',seen=(2025,))
    school('EastGazebo',Q.gazebo,817.2,749.7,start=2025,refs='S43 S44',seen=(2025,))
    school('SchoolPanels',Q.panels,start=2025,refs='S43 S44 S12',seen=(2025,))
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
    school('LanesFarm',L.farm,624.6,899.1,1.3,start=1871,end=1950,refs='M01 M06 A19',seen=(1871,1872,1898,1932,1938))
    school('LanesBarn',L.barn,636.7,854.5,185,start=1871,end=1950,refs='M01 M06 A19',seen=(1932,1938))
    # Wings of the yard and small buildings before the street. The names
    # are deliberately separate from the named Rivermead Farm on M08.
    school('LanesEast',U.long_shed,648,866,-85,start=1898,end=1950,refs='M26 M04 M06 A19',seen=(1910,1932))
    school('LanesWest',U.short_shed,618.8,865.5,95,start=1910,end=1950,refs='M04 M06 A19',seen=(1910,1932))
    entry('road','Plot416',U.roadside,694.7,26,-74,1898,1959,'M02 M03 M05',(1898,1910,1932))
    entry('road','PitTank',U.tank,757.1,62.7,-16,1932,1959,'M05',(1932,))
    entry('road','PitShed',U.short_shed,723.7,38.5,-17,1932,1959,'M05',(1932,))
    entry('road','LowerHouse',L.farm,734.7,-9.5,41,1932,1959,'M05 M08',(1932,))
    entry('road','LowerSheds',L.farm_sheds,720.3,.1,47,1932,1959,'M05 M08',(1932,))
    entry('road','RivermeadFarm',L.farm,734,-14,39,1959,1974,'M08 M11',(1959,1965))
    entry('road','FarmBarn',L.farm_sheds,719.5,-3,42,1959,1974,'M08 M11',(1959,1965))
    entry('road','BuildersYard',L.yard,779,169,-27,1959,1974,'M09 M12 R02',(1959,1967))
    entry('road','Windpump',U.windpump,706.3,32.6,19,1932,1959,'M05',(1932,))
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
    # The George has its own label and subviews at the crossing. Preserve
    # a single local frame for the facade, the yard and the flood garden.
    def inn(name,fn,x,y,first,refs,seen,level=3.68):
        c,s=cos(radians(-31)),sin(radians(-31))
        def make(b):
            with b.at(-x,-y):fn(b)
        entry('bridge',name,make,539.1+c*x-s*y,-441.5+s*x+c*y,-31,first,None,refs,seen,level)
    inn('TheGeorge',I.frontage,-1.135,-3.45,1820,'B01 M08 P04 B27 B28',(1871,1872,1898,1932,1959,1967,2016,2019))
    inn('InnReturn',I.return_wing,-.96,3.87,1932,'B01 M05 M08 M15 B27 B28',(1959,1974,2019))
    entry('bridge','Stable',L.stable,541,-419,-31,1898,2016,'B01 M08 M15 M22',(1959,1974))
    inn('RiversideTables',I.tables,7.57,12.4,2007,'P03 B05 B28',(2007,2019),3.47)
    # The willow is drawn around its own trunk rather than the pub origin.
    entry('bridge','GardenWillow',I.willow,561.78,-430.875,-31,2007,None,'P03 B05',(2007,),2.52)
    inn('InnNorth',I.car_park,-8.063,16.14,2016,'P04 B01 B05 B27 B28',(2019,),3.74)
    inn('InnSign',I.exterior,-2.661,-3.094,2016,'P04 B05 B27',(2016,2019))
    inn('InnDeck',I.decking,2.162,-3.72,2019,'B05 B27 B28',(2019,),3.68)
    entry('bridge','BoatHouse',L.boathouse,563,-398,56,1871,1974,'M01 M05 M08',())
    entry('bridge','RowingBoat',L.boat,576,-417,60,1932,1959,'M05',(),2.53)
    entry('companions','GoodCompanions',L.companions,575,458,78,1956,None,'M09 M12 B23 B25',(1959,1967))
    entry('companions','Parasols',L.garden,575,458,78,2014,None,'B25',())
    entry('companions','RedTelephone',L.phone,585.4,431.9,78,1959,1987,'M09 M12',(1959,1967))
    # X along the glass frontage, Y towards the railway. T26's floor
    # label is 40000 mm, 5 m above the shared datum. Keep a common origin
    # for both sign sets so the two photographic views line up.
    def cinema(name,fn,x,y,start,end,refs,seen):
        c,s=cos(radians(-17.35)),sin(radians(-17.35))
        entry('showcase',name,fn,696.14+c*x-s*y,-446.51+s*x+c*y,-17.35,
              start,end,refs,seen,5)
    cinema('Cinema',V.cinema,0,0,1996,None,'T24 T25 T26 T28 T30 T31 T32 T33 M22',(1996,1999,2015,2023,2025,2026))
    cinema('UpperScreens',V.upper,0,0,2002,None,'T25 T26 T27 T30 T31 T33 T53 T54',(2015,2023,2025))
    cinema('OriginalLetters',V.old_name,0,-30.665,1996,2015,'T24 T26 T28 T33',(1999,))
    cinema('CinemaLetters',V.new_name,0,-30.665,2015,None,'T25 T29 T30 T32',(2023,2026))
    def names(b):
        with b.at(-10.43,22.74):V.side_names(b)
    cinema('SideSigns',names,10.43,-22.74,2023,None,'T29 T30 T31 T32',(2023,2025))
    # Survey STA001 on T38 (PDF p27) underlies R8 (T39). Local origins
    # for the service lanes are in map/src/forecourt.js too. Elevation
    # T40 fixes the floor at 39.955 m AOD despite the lower value in T38.
    entry('showcase','FiveGuys',F.diner,696.58,-551.79,-17.314,2025,None,
          'T35 T36 T38 T39 T40 T45 T46 T48 T49 T50 T51 T52',(2025,2026),4.955)
    entry('showcase','OrderLanes',F.order,724.70,-555.68,-52.86,2025,None,
          'T36 T37 T39 T41 T42 T45 T49 T50',(2025,2026),4.02)
    entry('showcase','HeightBar',F.limit,738.09,-545.30,-52.86,2025,None,
          'T39 T44 T45 T46',(),3.815)
    entry('showcase','RestaurantPole',F.pole,673.99,-554.01,-47,2025,None,
          'T44 T45 T49',(2025,))
    entry('showcase','DriveGuide',F.guide,677.79,-539.49,162.686,2025,None,
          'T44 T45 T50',(2026,))
    entry('showcase','TriangleStation',T.station,1089,-537,-27.2,1986,None,'T12 T13 P18 M22',(2005,),8.51)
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
        ('Furniture','Lamp',H.lamp),('Furniture','Signal',T.signal),
        ('Transport','Pier',T.pier),('Transport','Car',T.vehicle),
        ('Transport','Saloon',lambda b:T.vehicle(b,vintage=True)),
        ('Transport','Wagon',T.wagon),('Transport','Engine',T.engine),
        ('Transport','TrafficLights',D.traffic),('Transport','CrossingRail',D.guardrail),
        ('Transport','BusStop',D.bus_marker),
        ('Furniture','PlayFenceWest',lambda b:Q.fence(b,20.5,14.05,2.2,1.42)),
        ('Furniture','PlayFenceEast',lambda b:Q.fence(b,17.45,13.25,2.9,2.65)),
        ('Furniture','PlanterBench',Q.planters),
        ('Furniture','Bench',lambda b:L.bench(b,0,0))]:
        create(group,n,f,1)
    for lod in range(3):
        for n in range(8):
            create('Trees',f'Oak{n}_{lod}',partial(H.tree,n=n),lod)
        for t in H.DIM:
            for n in range(1 if t=='shed' else 8):
                create('Houses',f'{t}{n}_{lod}',partial(H.dwelling,ty=t,n=n),lod)
