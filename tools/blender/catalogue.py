"""The Blender ↔ atlas placement manifest. Angle in degrees east of the X axis.

Keep the position of the principal objects in one place, with start inclusive,
end exclusive. The optional 'fixed' field is a level above the 35 m datum.
The absolute grid can be recovered even for objects without an OSM counterpart.
"""
import rivermead as R
import school as S
import addington as A
import addington_gardens as AG
import playground as Q
import inn as I
import cinema as V
import fiveguys as F
import companions as P
import library as B
import headley as N
import roadside as D
from math import radians, cos, sin
import landmarks as L
import centre as C
import before_shops as E
import precinct as J
import square as Z
import gardens as G
import nursery as Nursery
import transport as T
import flyover as Fly
import piazza as Piazza
import wharfedale as Wharf
import station as Station
import trains
import loddon as LD
from vehicles import vehicle,route500,goldline,flatbed
import streets as H
from planting import border
import rural as U
import wetland as W
import stud as Stud
import forecourt as Fuel
import moor as Moor
import pastures as Park
import bader as Bader
import chapel as Chap
import cedar as Ced
import cottages as Cot
import methodist as Meth
import oakwood as Oak
import memorial as Memorial
import woodford as Woodford
import bend as Bend
import estate as Estate
import green as Green
from functools import partial

def collection(create):
    def entry(place,name,fn,x,y,angle,start=1820,end=None,refs='',seen=(),fixed=None):
        create(place,name,fn,x,y,angle,start,end,refs.split(),list(seen),fixed)
    def school(name,fn,x=784,y=778,angle=1.1,start=1939,end=None,refs='M10 M13 S12 S01 S02',seen=(1959,1967,2026),fixed=None):
        entry('school',name,fn,x,y,angle,start,end,refs,seen,fixed)
    school('SeniorSchool',S.school,refs='M10 M13 S01 D80 D81 S02 S11 S12 S13 D61 D83',seen=(1959,1967,2000,2019,2026))
    school('EarlierFront',S.before,end=2005,refs='M10 M13 D80 D81',seen=(1959,1967,2000,2001))
    school('SouthExtensions',S.extensions,start=2005,refs='D80 D81 D82 S03 S02 S44 S12',seen=(2005,2019,2025,2026))
    school('SmallHall',S.small_hall,start=2000,refs='D80 D82 S11 S12 S13 D83',seen=(2000,2005,2026))
    school('GlassRoof',S.lantern,start=2025,refs='D82 S36 S44 D83',seen=(2025,2026))
    # Dates of evidence. The school's aerial views were published in 2025.
    # The newsletter corroborates use but cannot fix dimensions or a build year.
    school('ClimbingNet',Q.frame,796.3,739.5,start=2019,refs='S02 S43 S44 S46',seen=(2019,2025))
    school('YellowBar',Q.bar,790.1,739.8,start=2019,refs='S02 S43 S44 S46',seen=(2019,2025))
    school('MiddleGazebo',Q.gazebo,782.5,749,start=2019,refs='S02 S43 S44',seen=(2019,2025))
    school('PlayTunnels',Q.tunnels,766,737,start=2025,refs='S43 S44 S45 S46',seen=(2025,2026))
    school('PlayHouse',Q.house,752.9,731.55,-8,start=2025,refs='D84 S44 S49',seen=(2025,))
    school('CourtPlanting',S.courtyard_garden,start=2026,refs='S11 S13 D83',seen=(2026,))
    school('SchoolGate',S.gate,735.89,798.97,start=2026,refs='S11 D83',seen=(2026,),fixed=12)
    school('CoveredStand',S.cycle_shelter,731.03,790.2,start=2026,refs='S11',seen=(2026,))
    school('TyreSteps',Q.stepping,766.8,731.1,start=2025,refs='S43 S44 S45 S46',seen=(2025,))
    school('PlayTower',Q.tower,776.1,738.1,start=2025,refs='S43 S44 S45 S46',seen=(2025,))
    school('FieldShelter',Q.shelter,796,732.4,start=2025,refs='S43 S44',seen=(2025,))
    school('PlayBoat',Q.boat,743.8,736.4,55,start=2025,refs='S43 S44 S45 S46',seen=(2025,2026))
    school('WestBox',Q.low_boxes,752.45,751.46,start=2025,refs='S43 S44',seen=(2025,))
    school('EastBox',Q.low_boxes,791.21,750.68,start=2025,refs='S43 S44',seen=(2025,))
    school('LowTable',Q.low_table,796.91,752.35,36,start=2025,refs='S44',seen=(2025,))
    for name,u in [('LeftSeat',795.53),('RightSeat',805.33)]:
        school(name,Q.outside_seat,u,755.91,start=2025,refs='S44',seen=(2025,))
    school('WestGazebo',Q.gazebo,747.6,748.2,start=2025,refs='S43 S44',seen=(2025,))
    school('EastGazebo',Q.gazebo,817.2,749.7,start=2025,refs='S43 S44',seen=(2025,))
    school('SchoolPanels',S.solar,start=2025,refs='S43 S44 S12',seen=(2025,))
    school('EastAnnexe',R.annexe,855,804,start=1959,end=1974,refs='M10 M13 D80 D89',seen=(1959,1967))
    school('EastBlock',R.portable,858,788,start=1967,end=1974,refs='M13 D80 D89',seen=(1967,))
    school('TwoCourts',R.tennis,885.3,798.5,start=1959,end=1974,refs='M10 M13 S10 D80 D89',seen=(1959,1967))
    # M10/M13. Two short footprints precede the long western ranges.
    school('WestBlock',partial(R.west_hut,length=9.0,depth=5.3),733.3,750.9,91.5,start=1959,end=2014,refs='M10 M13',seen=(1959,1967))
    school('WestStore',partial(R.west_hut,length=9.5,depth=6.2),735.9,740.7,91.5,start=1959,end=2014,refs='M10 M13',seen=(1959,1967))
    school('WestRange',R.west_hut,735.4,718.8,88.1,start=1967,end=2000,refs='M13 S35 S37 D80',seen=(1967,))
    school('WestEnd',partial(R.west_hut,length=26.7,depth=6.7),734.2,689.4,87.9,start=1967,end=2000,refs='M13 S35 S37 D80',seen=(1967,))
    # Display cuts only. Use the 1974 file for the broad campus change.
    # D80 is the first later context plan with the east block. The 2006
    # survey resolves individual corners, ramps and two temporary units.
    def neighbour(key,fn,x,y,start,z,refs,when=(2000,2006),angle=1.59):
        school(key,fn,x,y,angle,start,2012,refs,when,z)
    neighbour('AddingtonNorth',A.ash,832.5,837.9,1974,10.64,'S32 D80 D85 D87 D88 D89')
    neighbour('AddingtonEast',A.east,893.22,788.39,1974,12.12,'D80 D85 D86 D90 D91 S31')
    neighbour('AddingtonWest',A.west,779.57,826.22,1980,10.91,'D80 D85 D86 D87 S31')
    neighbour('PoolHall',A.possible_pool,874.6,759.66,1988,12.16,'S32 S38 D80 D85 D86 D89')
    neighbour('EastPortable',A.modular,904.34,762.05,2006,12.18,'S20 D86 D90',(2006,),91.59)
    neighbour('LinkedRoom',partial(A.modular,length=11.7,depth=8.47,link=True),858.59,827.93,2006,10.3,'S21 D86 D91',(2006,))
    for title,group in AG.groups.items():
        x,y,z=group['origin']
        school(title,partial(AG.build,key=title),x,y,0,2013,None,'D61 D78 D92 D93 D94 D95 D96 S11 S23',(2013,2014,2026),z)
    chapel_site=(673.35,965.35,-93)
    school('Chapel',Chap.chapel,*chapel_site,start=1834,refs='M01 M06 C02 L09 P15 L10 D97 D98 D99 K01 K02 D61',seen=(1834,1871,1872,1898,1932,1959,1967,1969,1982,2004,2009,2025))
    school('ChapelPorch',Chap.porch,*chapel_site,start=1959,end=1986,refs='M10 M13 K27 D98',seen=())
    school('ChapelRail',Chap.rail,*chapel_site,start=1834,end=1986,refs='L09 D97 P15 K27',seen=(1969,1982))
    school('ChapelWall',Chap.wall,*chapel_site,start=1986,refs='D97 L09 P15 L10',seen=(2004,))
    school('ChapelReturn',Chap.south,*chapel_site,start=1959,refs='M10 M13 D98 D99 K01 K02',seen=(1959,1967,2009,2025))
    school('ChapelLeanTo',Chap.north,*chapel_site,start=1986,refs='D98 D99 K01 P15',seen=(2004,2009))
    school('ChapelHall',Chap.hall,688,944.2,-9,start=1959,refs='M10 M13 D98 K02 D61 K31',seen=(1959,1967,2009,2025))
    school('ChapelHallEnd',Chap.hall_end,688,944.2,-9,start=1970,refs='K02 D61 K32',seen=(1970,2025))
    # M01 / M26 / M04 / M06. The name changes. All four principal
    # footprints are already present in the earliest detailed survey.
    for name,fn,x,y,yaw in [
        ('LanesBarn',U.barn,634.43,854.52,182.8),
        ('LanesEast',U.long_shed,646.91,864.98,-84.7),
        ('LanesWest',U.west_shed,617.99,865.51,95.2),
        ('LanesYard',U.yard,633.61,873.41,5)]:
        school(name,fn,x,y,yaw,start=1871,end=1950,refs='M01 M26 M04 M06 A19',seen=(1871,1872,1898,1910,1932,1938))
    # The same large house can be followed on M10 and M13 after the
    # farm buildings go. Reusing this shell at Cedar Place is a hypothesis.
    cedar_plot=(625.04,898.17,3)
    school('LanesFarm',Ced.farm,*cedar_plot,start=1871,refs='M01 M26 M04 M06 M10 M13 M14 A19 K03 K04 K07 K09 D61',seen=(1871,1872,1898,1910,1932,1938,1959,1967,2004,2021,2023),fixed=12.45)
    school('LanesStack',Ced.stack,*cedar_plot,start=1871,end=1979,refs='M04 M06 M10 M13 K07',seen=(1910,1932,1959,1967),fixed=12.45)
    school('CedarFirst',Ced.first,*cedar_plot,start=1979,refs='K04 K05 K06 K07 K08 K09 D61 L02',seen=(1979,2004,2021,2023),fixed=12.45)
    school('CedarArch',Ced.passage,*cedar_plot,start=1993,refs='K04 K05 K07 K08 K09 D61',seen=(1993,2004,2021,2023),fixed=12.45)
    school('CedarBungalows',Ced.bungalows,*cedar_plot,start=1993,refs='K04 K05 K07 K08 K09 D61',seen=(1993,2004,2021,2023),fixed=12.45)
    school('GreatCedar',Ced.cedar,629.87,888.26,0,start=1975,end=2021,refs='K06 K08 K09 K10',seen=(1975,2019))
    school('LanesSouth',U.south_shed,605.67,845.89,95,start=1871,end=1932,refs='M01 M26 M04 M06',seen=(1871,1872,1898,1910))
    entry('road','Plot416',U.roadside,694.7,26,-74,1898,1959,'M02 M03 M05',(1898,1910,1932))
    entry('road','PitTank',U.tank,757.1,62.7,-16,1932,1959,'M05',(1932,))
    entry('road','PitShed',U.short_shed,723.7,38.5,-17,1932,1959,'M05',(1932,))
    # M05's residual is of the same order as the apparent shift. Keep
    # all three descriptions registered to the detailed M08/M11/M15 plan.
    bend=(734.1,-12.65,39.6)
    strip=(720.48,-3.21,48.15)
    entry('road','LowerHouse',Bend.bend_house,*bend,1932,1959,'M05 M08 D61',(1932,),8.46)
    entry('road','LowerSheds',Bend.short_range,*strip,1932,1959,'M05 M08',(1932,),9.34)
    entry('road','RivermeadFarm',Bend.bend_house,*bend,1959,1974,'M08 M11 D61',(1959,1965),8.46)
    entry('road','FarmBarn',Bend.short_range,*strip,1959,1974,'M08 M11',(1959,1965),9.34)
    entry('road','BendHouse',Bend.bend_house,*bend,1974,None,'M15 D61 D62 D63',(1974,2011),8.46)
    entry('road','BuildersYard',Bend.yard,780.66,169.36,-28.43,1959,2002,'M09 M12 R02 D68 D71 D72 D73 D79',(1959,1967,2001),9.02)
    entry('road','YardEntrance',Bend.gate_building,756.72,201.41,-14.6,1959,1997,'M09 M12 D70 D75 D76 D78',(1959,1967),9.95)
    def estate(key,start,refs,seen):
        x,y,z=Estate.plans[key]['origin']
        entry('road',key,partial(Estate.build,key=key),x,y,0,start,None,refs,seen,z)
    estate('BendPairs',1965,'M11 M15 D61 D64 D65 D69',(1965,1974))
    estate('StreetPairs',1967,'M12 D61 D64 D65 D69',(1967,))
    estate('EastHouses',1967,'M12 M14 D61 D68 D74',(1967,))
    estate('GarageCourts',1967,'M12 D61 D74',(1967,))
    estate('WestPairs',1974,'M12 D61 D68 D74 D77 R24 R25',(2003,))
    estate('Terraces',1974,'M12 M14 D61 D66 D67 D68 D74 D77 R24 R25',(2003,2013,2018))
    Green.register(entry)
    estate('Carpenters',2002,'D61 D71 D72 D73 D74 D78 M22',())
    entry('road','Windpump',U.windpump,706.3,32.6,19,1932,1959,'M05',(1932,))
    # M02, M03 and M05 show a narrow crossing several metres south of
    # the newer centreline. Model the changes within the intervals, not
    # precise opening dates. K59 shows the side barrel and path in snow.
    entry('bridge','Turnpike',LD.turnpike,550.15,-475.97,-32,1820,1918,'B07 B16 E05 M02 M03',(1898,1910),2.39)
    wide_road=1938
    entry('bridge','FirstWidening',lambda b:LD.highway(b,'short'),550.76,-474.99,-32,1918,wide_road,'B07 B08 M05',(1932,),2.52)
    entry('bridge','WideCrossing',lambda b:LD.highway(b,'wide'),551.85,-473.24,-32,wide_road,2007,'B08 B17 M08 M11 M15',(1959,1965,1974),2.52)
    entry('bridge','GreenRail',lambda b:LD.highway(b,'green'),551.85,-473.24,-32,2007,2014,'B08 M15 P01',(2007,),2.52)
    entry('bridge','LoddonBridge',LD.highway,551.85,-473.24,-32,2014,None,'B08 M08 P01 P02 M22 K60 K61 K62 D61',(2014,2015,2020),2.52)
    entry('bridge','LowArch',LD.low_arch,562.464,-341.064,-14.478,1849,None,
          'M01 M05 M08 M15 M22 D61 J19 J30',(1871,1872,1932,1959,1974,2017),6.26)
    entry('bridge','ArchPlates',LD.low_warnings,562.464,-341.064,-14.478,2017,None,
          'J19 J29 J30 J31',(2017,),6.26)
    entry('bridge','QuarterPost',LD.quarter_mile,568.63,-346.04,165.522,1959,None,
          'M08 M15 J28',(1959,1974),11.948)
    entry('bridge','BrickRailwayArch',LD.railway,626.68,-359.25,-16.15,1849,None,'B15 E05 M01 M08 M15 P02 K59 M22 D61',(1871,1872,1959,1974,2000,2015),2.52)
    # M02, M03, M05 and M16–17. Keep the same two datums for
    # the main group, with different small ranges and site uses.
    def garden(name,draw,x,y,a,s,e,refs,seen=(),z=None):
        entry('bridge',name,draw,x,y,a,s,e,refs,seen,z)
    garden('RoadResidence',G.road_house,632.9,-551.12,63.5,1898,1974,'M02 M03 M05 K73 M16 M17',(1898,1910,1932,1959),4.047)
    garden('RiverYard',G.early_yard,580.72,-610.72,-37,1898,1928,'M02 M03 M05',(1898,1910),3.57)
    garden('TeaRooms',G.tea_rooms,580.72,-610.72,-37,1898,2001,'M02 M03 M05 K73 B13 B14 M16 M17 K74 K75',(1898,1910,1932,1959,1974),3.57)
    garden('GardenTerrace',G.veranda,580.72,-610.72,-37,1928,1959,'K73 M05 B13 B14',(),3.57)
    garden('DanceHall',G.dance_hall,594.68,-600.34,53,1928,2001,'K73 M05 B13 B14 M16 M17 K74 K75',(1932,1959,1974),3.649)
    garden('TeaBungalow',G.bungalow,586.12,-541.23,0,1928,2009,'K73 M05 M16 M17 K76 K77',(1932,1959,1974,2005),3.912)
    # The catalogues give counts. The map labels the enclosure.
    garden('GardenCourt',G.grass_court,594,-646.5,10.5,1932,1959,'M05 B13 B14',(1932,),3.429)
    garden('SouthCourt',G.grass_court,601.14,-685.09,10.5,1939,1959,'B13 B14 M05',(),3.351)
    garden('Cubicles',G.cubicles,616,-667,-79.5,1942,1959,'B14',(),3.494)
    garden('DivingBoards',G.dive,555.74,-639.5,-79.5,1939,1959,'M05 B13',(),3.073)
    garden('SmallGreenhouse',G.glasshouse,610.3,-577,-37,1942,1959,'B14 M05',(),3.811)
    # The George has its own label and subviews at the crossing. Preserve
    # a single local frame for the facade, the yard and the flood garden.
    def inn(name,fn,x,y,first,refs,seen,level=3.68,last=None):
        c,s=cos(radians(-31)),sin(radians(-31))
        def make(b):
            with b.at(-x,-y):fn(b)
        entry('bridge',name,make,539.1+c*x-s*y,-441.5+s*x+c*y,-31,first,last,refs,seen,level)
    inn('TheGeorge',I.frontage,-1.135,-3.45,1820,'B01 M08 P04 B27 B28',(1871,1872,1898,1932,1959,1967,2016,2019))
    inn('InnReturn',I.return_wing,-.96,3.87,1820,'B01 M01 M02 M05 M08 M15 B15 B16 B27 B28',(1871,1898,1932,1959,1974,2019))
    inn('EarlyLights',I.first_windows,5.49,-1.11,1820,'B01 B15',(),last=1910)
    inn('RiverBays',I.projections,5.49,-1.11,1910,'B01 B16 B27 K66',(2000,2019))
    inn('Stable',I.outbuildings,-9.65,20.48,1871,'M01 M02 M03 M05 M08 M11 M15 B06',(1871,1898,1910,1932,1959,1965,1974),3.74,1999)
    inn('HangingBoard',I.inn_board,3.63,-10.62,1898,'B16 M02 B06',(),last=1999)
    inn('InnNorth',I.car_park,-8.063,16.14,1999,'B01 B06 K63 K64 K65 B05 B27 B28 K72',(1999,2000,2019))
    inn('RiverFence',I.old_fence,9.67,-2.54,2000,'K66 K62 B05',(2000,2014),last=2019)
    inn('RiversideTables',I.tables,7.57,12.4,2007,'P03 B05 B28',(2007,2019),3.47,2023)
    # The willow is drawn around its own trunk rather than the pub origin.
    entry('bridge','GardenWillow',I.willow,561.78,-430.875,-31,2000,None,'P03 B05 K66',(2000,2007),2.52)
    inn('InnPorch',I.porch,-8.69,-.47,2010,'K68 P04 K72',(2010,2016))
    inn('GreenBoard',I.green_sign,1.29,-9.13,2010,'K68 K62 P04',(2014,),last=2015)
    inn('InnSign',I.exterior,-2.661,-3.094,2015,'P04 B05 B27 K69 K70 K71',(2015,2016,2019,2022))
    inn('InnDeck',I.decking,2.162,-3.72,2019,'B05 B27 B28',(2019,),3.68)
    inn('TimberScreen',I.arbour,11.13,-2.39,2022,'K69 K70 B05 K72',(2022,2023))
    inn('Courtyard',lambda b:I.tables(b,True),7.57,12.4,2023,'K72 B05 B28',(2023,),3.47)
    inn('BlueParasols',I.front_sunshades,-4.72,-7.37,2023,'K72 K69',(2023,))
    # M03 and M05 place the shed at an angle beside the narrow crossing.
    # Keep the landing on the inn bank, with its open end over the water.
    # The wider deck occupies this site in M08. Its display date is an
    # estimate after the B08 contract, not a recorded demolition date.
    entry('bridge','BoatHouse',L.boathouse,542.54,-460.48,51,1871,wide_road,'M01 M02 M03 M05 M08 B03 B08',(1871,1898,1910,1932),3.08)
    entry('bridge','RowingBoat',L.boat,550.59,-463.66,59,1871,wide_road,'B15 B03 M01 M05 M08 B08',(),2.412)
    entry('bridge','BridgePhone',L.phone,524.53,-466.86,148,1959,1987,'M08 M11 M15',(1959,1965,1974))
    Fuel.register(entry)
    # The joined shop, pub wings and two bows share the same axes across
    # the 2003 and 2019 surveys. Only the refitted frontage changes in 2023.
    def corner(key,geometry,start,end,refs,seen):
        entry('companions',key,geometry,575,458,80,start,end,refs,seen,13.86)
    corner('GoodCompanions',P.shell,1956,None,'B23 M09 M12 D01 D02 D03 M22',(1959,1967,2003,2019,2023))
    corner('CornerFrames',P.finish,1956,2023,'D01 D02 D03 B25',(2003,2019))
    corner('PubGarden',P.fixtures,2019,None,'D02 D04',(2019,))
    corner('CornerRefit',partial(P.finish,modern=True),2023,None,'D05 D06',(2023,))
    corner('Parasols',P.umbrellas,2023,None,'D05 D06',(2023,))
    entry('companions','RedTelephone',L.phone,585.4,431.9,78,1959,1987,'M09 M12',(1959,1967))
    # X along the glass frontage, Y towards the railway. T26's floor
    # label is 40000 mm, 5 m above the shared datum. Keep a common origin
    # for both sign sets so the two photographic views line up.
    def cinema(name,fn,x,y,start,end,refs,seen):
        c,s=cos(radians(-17.35)),sin(radians(-17.35))
        entry('showcase',name,fn,696.14+c*x-s*y,-446.51+s*x+c*y,-17.35,
              start,end,refs,seen,5)
    cinema('Cinema',V.cinema,0,0,1996,None,'T24 T25 T26 T28 T30 T31 T32 T33 T38 M22 J17 J18 J21 J25 D61',(1996,1999,2007,2015,2017,2022,2023,2025,2026))
    cinema('UpperScreens',V.upper,0,0,2002,None,'T25 T26 T27 T30 T31 T33 T53 T54 J17 D61',(2007,2015,2023,2025))
    cinema('OriginalLetters',V.old_name,0,-30.665,1996,2015,'T24 T26 T28 T33 J17',(1999,2007))
    cinema('CinemaLetters',V.new_name,0,-30.665,2015,None,'T25 T29 T30 T32 J18 T50',(2022,2023,2026))
    def names(b):
        with b.at(-10.43,22.74):V.side_names(b)
    cinema('SideSigns',names,10.43,-22.74,2022,None,'T29 T30 T31 T32 J18',(2022,2023,2025))
    cinema('CinemaRecess',V.recess,0,0,1996,2015,'T26 T28 T33 J21',(1999,))
    cinema('CinemaATM',V.machine,0,0,1999,2015,'T33 J21 J22',(1999,))
    cinema('FirstCafe',partial(V.cafe,later=False),0,0,2015,2019,'T10 J23 J24',(2018,))
    cinema('CoffeeFront',partial(V.cafe,later=True),0,0,2019,None,'J24 J18 T30 T50 T10',(2022,2023,2026))
    cinema('ProgrammeBoards',partial(V.display,lit=False),0,0,1996,2015,'T26 T28 J17',(1999,2007))
    cinema('LitBoards',partial(V.display,lit=True),0,0,2015,None,'T25 T29 T30 T31',(2023,2025))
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
    entry('showcase','DinerFence',F.barriers,696.58,-551.79,-17.314,2025,2026,'T48 T49 T45',(2025,),4.955)
    entry('showcase','DinerBins',F.bins,696.58,-551.79,-17.314,2026,None,'T50 T45',(2026,),4.955)
    entry('showcase','DriveGuide',F.guide,677.79,-539.49,162.686,2026,None,
          'T44 T45 T50',(2026,))
    entry('showcase','RailOverRoad',D.rail_span,812,-415.63,-18.971,1973,None,
          'T06 M15 M17 J15 M22 D61',(1974,2016),3.25)
    # Physical evidence and a planning permission have different dates.
    def nursery(name,fn,x,y,a,start,end,refs,seen,z):
        entry('showcase',name,fn,x,y,a,start,end,refs,seen,z)
    def range_roof(name,fn,start,end,refs,seen):
        nursery(name,fn,652,-738,2.8,start,end,refs,seen,3.462)
    nursery('RaisedGable',Nursery.replacement,584.07,-552.931,-21.61,2009,None,'K76 K77 K78 K75 D61',(2011,),3.941)
    range_roof('NurseryShop',Nursery.reception,1991,None,'K74 K75 K79 K80 K81 K82 K83 K85 K86 D61',(2000,2003,2007,2009,2011,2020))
    range_roof('NurseryGlass',Nursery.glass_rows,1996,None,'K74 K75 K82 K85 K86 D61',(2000,2011,2020))
    range_roof('PlantBenches',Nursery.displays,1991,None,'K74 K75 K85 K96',())
    range_roof('NurserySign',Nursery.front_old,2003,2021,'K79 K80 K81 K82',(2007,2008,2009))
    range_roof('GardenEntrance',Nursery.front_new,2021,None,'K96 K86 K85',())
    nursery('NurseryHouse',Nursery.old_office,635.7,-622.2,100.7,2000,None,'K74 K75 K79 K82 K83 K84 D61',(2000,2003,2007,2011,2012),3.674)
    nursery('PotDisplay',Nursery.baskets,635.7,-622.2,100.7,2007,2011,'K79 K84',(2007,),3.674)
    nursery('TallGardenSign',Nursery.old_board,652.7,-600.74,131.2,2007,2011,'K79 K84',(2007,),3.804)
    nursery('FishShop',Nursery.aquatic,645.7,-812.36,7.61,2007,None,'K79 K85 K86 K93 M22 D61',(2007,2011,2020),3.398)
    nursery('WestShop',Nursery.west_shop,608.65,-693.5,3.32,2000,None,'K74 K81 K82 K87 K88 D61',(2003,2008,2011,2021),3.89)
    nursery('WestPaint',Nursery.shop_face,608.65,-693.5,3.32,2000,2021,'K81 K82 K87',(2008,),3.89)
    nursery('AnimalSign',partial(Nursery.shop_face,late=True),608.65,-693.5,3.32,2021,None,'K87 K88 K93',(2021,),3.89)
    nursery('ShopPlay',Nursery.play,641.64,-693.042,0,2008,2014,'K81 K82',(2008,),3.42)
    nursery('Valet',Nursery.wash,665.66,-608.89,131.18,2017,None,'K82 K89 K90 K91 K93',(2017,2021,2025),3.527)
    nursery('DisplayRoom',Nursery.showroom,620.3,-582.1,-38.1,2000,2025,'K74 K75 K92 K93 K94',(2011,),3.711)
    nursery('ShopReturn',Nursery.showroom_extension,620.3,-582.1,-38.1,2025,None,'K92 K93 K94',(2025,),3.711)
    nursery('Depot',partial(Nursery.shed_sales,storage=True),598.6,-578.08,-34.77,2010,2021,'K95 K97',(2010,2017),3.765)
    nursery('Sheds',Nursery.shed_sales,598.6,-578.08,-34.77,2024,None,'K95 K97 K93',(2024,),3.765)
    entry('showcase','LaneArch',Station.arch,1189.92,-590.84,-2.18,1849,None,'B15 E05 V48 M18 M22 V43 V44 D61',(1871,1959,1987,2021,2024),4.105)
    entry('showcase','DividedArch',Station.barrier,1189.92,-590.84,-2.18,2021,None,'V43 V44 M22',(2021,2024),4.105)
    def station(name,fn,start,end,refs,seen):
        entry('showcase',name,fn,*Station.plan['origin'],start,end,refs,seen,8.7)
    station('TriangleStation',Station.platform,1986,None,'V38 V39 V40 V47 V48 T12 T13 M22 D61',(1987,2011,2014,2025))
    station('PlatformStairs',Station.stairs,1986,None,'V42 V43 V48 T12 M22 D61',(2021,))
    station('BRSigns',Station.signs,1986,2011,'V38 T12',(1987,))
    station('StationSigns',partial(Station.signs,modern=True),2011,None,'V39 V40 V45 V46 V47',(2011,2014,2016,2017,2025))
    station('TactileStrip',Station.tactile,2014,None,'V40 V47 T13',(2014,2025))
    for name,road,start,end,refs,seen in [
            ('NorthFlyover','north',1974,None,'M15 T07 M22 V95 D61 P05 P19 V96',(1974,2007,2012,2020)),
            ('SouthFlyover','south',1974,None,'M15 T07 M22 V95 D61 P05 P19 V96',(1974,2007,2012,2020)),
            ('RiverFeeder','ramp',1974,None,'M15 M22 V95 D61 P19 V96 V97 V98',(1974,2007,2012,2020)),
            ('CurvedSlip','bend',1974,1995,'M15 T07',(1974,)),
            ('BusSlip','bus',1995,None,'V95 M22 D61 V96 V97 V98 T09',(2007,2012,2013,2020))]:
        entry('showcase',name,partial(Fly.run,axis=road),680,-310,0,start,end,refs,seen,3.03)
    entry('showcase','RiverQuays',Fly.banks,680,-310,0,1974,None,
          'V95 V96 V97 M22 D61',(2012,2020),3.03)
    entry('showcase','PaintedPiers',partial(Fly.artwork,later=False),680,-310,0,2011,2022,
          'V95 V96 J11 J12 J32',(2011,2012,2014,2018),3.03)
    entry('showcase','WinterPiers',partial(Fly.artwork,later=True),680,-310,0,2022,None,
          'V95 J07 J08 J09 J13',(2022,2023),3.03)
    for name,x,y,deg in [('StopSouth',790.19,-367.93,-17.18),('StopNorth',826.51,-250.71,194.47)]:
        entry('showcase',name,partial(Fly.shelter,first=name=='StopNorth'),x,y,deg,1996,2015,
              'V98 V95 T09 T10 V11 J04 J05 V82 J35 J36 J37 J38',(2012,2013,2014))
    entry('showcase','SteppedDepot',Piazza.sheds,1214,-447,-2.13,1987,2009,
          'V48 V84 V85',(1987,2007),4.328)
    def plaza(name,fn,start=2010,end=None,refs='V85 V86 D61 M22 V79 V93',seen=(2021,)):
        entry('showcase',name,fn,1306.18,-464.8,-3.7,start,end,refs,seen,7.516)
    plaza('Hotel',Piazza.hotel,refs='V86 V87 V88 M22 V74 V75 V79 V91 V92 D61 T17',seen=(2011,2021,2026))
    plaza('FirstHotelName',partial(Piazza.nameplate,later=False),2010,2021,'V88 V74 V86',(2011,))
    plaza('LaterHotelName',partial(Piazza.nameplate,later=True),2021,None,'V89 V90 V91 V75 T17',(2021,2026))
    plaza('OfficeSquare',Piazza.plaza,refs='V85 M22 V74 V79 V92 D61',seen=(2011,2021))
    plaza('SouthOffices',Piazza.offices,refs='V93 V85 V86 M22 V75 V79 D61')
    plaza('NorthOffices',partial(Piazza.offices,north=True),refs='V93 V85 V86 M22 D61 T17',seen=(2026,))
    plaza('Pavilion',Piazza.pavilion,refs='V94 V85 V79 M22 D61')
    entry('showcase','WharfedaleBridge',Wharf.bridge,1187.6,-474.2,0,2011,None,
          'V73 V74 V75 V76 V79 V80 M22 D61',(2011,2021),4.31)
    entry('showcase','DeckWorks',Wharf.construction,998.84,-451.04,-25.64,2021,2023,
          'V65 V67 V68 V69 V71 V76',(2021,),4.17)
    entry('showcase','UpperDeck',Wharf.carpark,998.84,-451.04,-25.64,2023,None,
          'V66 V67 V70 V71 V72 V81 T17 T18 D61',(2023,2026),4.17)
    entry('showcase','BusShelter',Wharf.shelter,1178.56,-530.14,-81.7,2023,None,
          'V81 V71 V77 V78 V82 V83 T18 M22 D61 J46',(2024,),4.287)
    entry('showcase','StationForecourt',Wharf.turning,1178.56,-530.14,0,2023,None,
          'J46 V81 V71 V70 V66 D61 V68',(2023,),4.287)
    entry('showcase','LinesideRange',Wharf.lineside,1154.27,-550.77,-26.91,1987,None,
          'M22 D61 V68 V69 V41',(2021,),4.43)
    entry('showcase','BookingOffice',Station.booking,1178.1,-559,153.06,1986,None,'V41 V42 P18 T12 V48 V49 M22 D61',(2005,2013,2021),4.304)
    def shops(name,fn,x,y,a,start,end,refs,seen=(),base=None):
        entry('precinct',name,fn,x,y,a,start,end,refs,seen,base)
    shops('Chequers',E.chequers,138.14,1274.4,-74.1,1847,1965,'M01 M19 M20 L04 D57',(1871,1872,1932,1959))
    shops('EastLodge',E.lodge,77.3,1297.5,103.45,1898,1948,'M26 M27 C34 C02',(1898,1932))
    shops('StJohnBosco',E.bosco,69.52,1294.9,103.45,1948,1967,'C02 C33 M19 M20 D59 D60',(1948,1959,1966))
    shops('Presbytery',E.presbytery,64.32,1278.87,103.45,1959,1967,'C02 M19 M20 D59 D60',(1959,1966))
    shops('OldHall',E.schoolroom,76.8,1254,106.9,1956,1967,'C02 M19 M20 D59 D60',(1959,1966))
    shops('EarlyBank',J.bank,99.7,1242,21.5,1966,1970,'M20 M21',(1966,))
    shops('EastChequers',J.first,144.3,1261.45,-74.44,1965,None,'M20 M21 C01 C06 D14 D30 D37 D58',(1966,1974,2008,2023))
    shops('PrintRow',J.printers,161.33,1199.18,-80,1965,None,'M20 M21 C01 D31 D38 P12',(1966,1974,2012,2025))
    shops('WestCorner',J.west,110.8,1272.05,110.66,1974,None,'M21 P09 D31 D49',(1974,2007,2022))
    def arcade(name,fn,start,end,refs,seen):
        shops(name,fn,128.2,1197.5,96.85,start,end,refs,seen,19.456)
    arcade('WestArcade',J.arcade,1970,None,'M21 C01 D39 D40 D44 D45 D46 D50',(1970,1974,2009,2020))
    arcade('WestRidge',J.upper,2009,None,'D44 D45 D46 P12',(2009,2020,2025))
    arcade('FirstWaitrose',J.food_sign,1970,1983,'C01 D39 D40',(1970,1981))
    arcade('FrozenFood',partial(J.food_sign,late=True),2015,None,'D44 D47 C01',(2015,))
    # Each west frontage is measured from the south end. The 1974 map
    # shows a gap between the earlier bank and Woodley House.
    for name,fn,chain,first,refs,seen in [
        ('SouthArcade',J.old_south,-31.715,1974,'M21 C01 D48',(1974,2022)),
        ('GabledShops',J.cottages,-3.275,1997,'D48 D51 D52',(2022,)),
        ('WoodleyHouse',J.woodley_house,28.443,1974,'M21 D53 D54',(1974,2014))]:
        shops(name,fn,122.15+chain*cos(radians(78.3)),1109.2+chain*sin(radians(78.3)),78.3,first,None,refs,seen,19.455)
    shops('SouthParade',J.cockayne,155,1155.15,-102.53,1995,None,'D55 D56 P12',(2013,2025))
    shops('Waitrose',J.waitrose,151.7,1140.3,-102.53,1983,None,'C01 D39 D40 D41 D42 D43',(1983,2003,2009,2013),19.497)
    shops('Clock',Z.clock,144.07,1201.47,14.8,1971,None,'C01 P11 P12 D31 D32',(2022,2025))
    shops('Market',Z.market,145.4,1186.69,14.8,2022,None,'P11 P12 D31',(2022,))
    shops('RedBox',Z.postbox,138.32,1200.81,14.8,2016,None,'D32 P12',(2016,2025))
    shops('Sail',Z.play,146.1,1195.87,14.8,2016,None,'P11 P12 D32 D31',(2016,2022,2025))
    shops('GardenWall',Z.low_wall,144.67,1156.7,6.8,2020,None,'C07 P12 M22',(2020,2025))
    shops('BedShrubs',Z.shrubs,144.67,1156.7,6.8,2024,None,'J44 J43 C07',(2024,2025))
    shops('Refill',Z.refill,138.353,1157.189,-83.2,2025,None,'J43 J44 M22 C07',(2025,))
    shops('ParadeBoards',J.parade_signs,155,1155.15,-102.53,2025,None,'J43 M22',(2025,))
    shops('Stage',Z.stage,131.015,1269.17,15.41,2017,None,'D32 D33 D34 D35 D36',(2017,))
    def cottage(name,fn,start,end,refs,seen=()):
        entry('crockhamwell',name,fn,109,885,-104,start,end,refs,seen,18.1)
    cottage('RoadsideCottage',Cot.cottage,1871,None,'M01 M06 M26 M28 M29 C36 L02 L11 K12 K14 K15 D61',(1871,1932,1959,1967,2007,2026))
    cottage('OldShed',Cot.outbuilding,1932,1967,'M06 M28',(1932,1959))
    cottage('CottageWing',Cot.return_wing,1967,None,'M29 K14 K15 D61',(1967,2007,2026))
    cottage('CottageRear',Cot.later,2011,None,'K12 K14 K15 K16 D61',(2023,2026))
    def fosters(name,fn,start,refs,seen=()):
        entry('crockhamwell',name,fn,318,675,-39.7,start,None,refs,seen,19.15)
    fosters('FostersPair',Cot.fosters,1871,'L02 L11 M01 M26 M06 M28 M29 K13 K17 D61',(1871,1932,1959,1967,2016))
    fosters('FostersFront',Cot.restored,2007,'K13 L11 D61',(2025,))
    fosters('FostersPorch',Cot.porch,2019,'K13 K17 D61',(2025,))
    def church(name,fn,start,end,refs,seen):
        entry('crockhamwell',name,fn,149.7,841.7,-46.4,start,end,refs,seen,15.74)
    church('MainHall',Meth.main_hall,1963,None,'M29 L02 K18 K19 K26 K29 K30 K33 D61',(1963,1967,1982,2014))
    church('UpperHall',Meth.scout_hut,1967,None,'M29 K19 K24 K28 K30 D61',(1967,1982,2014))
    church('UpperHallBefore',partial(Meth.upper_windows,new=False),1967,2015,'K24 K28 K23',(1982,2014))
    church('UpperHallAfter',partial(Meth.upper_windows,new=True),2015,None,'K23 K24 K19',(2015,))
    church('StennerRoom',Meth.stenner,1976,None,'K30 K19 D61',(1982,2023))
    church('ChristChurch',Meth.worship,1982,None,'K18 K19 K20 K25 K26 K28 K30 D61',(1982,2005,2014,2023))
    church('HallLights',Meth.new_lights,1985,None,'K30 K26 K25',(1985,2014))
    church('SanctuaryGlass',Meth.coloured,1986,None,'K20 K21 K22 K30',(1986,2016))
    church('SouthGlass',Meth.symbols,2016,None,'K20 C02',(2016,))
    def pool(name,fn,start,end,refs,seen):
        entry('library',name,fn,261.63,1195.27,17.33,start,end,refs,seen,19.44)
    pool('SwimmingPool',B.pool,1974,None,'M21 D08 D11 D09',(1974,2021))
    pool('PoolWater',B.pool_water,1974,1986,'M21',())
    pool('FormerBasin',B.pool_closed,2021,None,'D08 D09',(2021,2022))
    entry('library','PrintingWorks',C.works,202.7,1233.1,17.7,1966,1986,'M20 M21 D28 D29',(1966,1974))
    def parade(name,fn,start,end,refs,seen):
        entry('library',name,fn,201.8,1231,198.7,start,end,refs,seen,19.744)
    parade('LibraryParade',N.parade,1986,None,'D13 D14 D15 M22',(2022,2023))
    parade('ParadeHip',N.hip,1986,2026,'D13 D14 D15 D18',(2022,2023))
    parade('ParadeSigns',N.signs,2019,None,'D14 D20',(2023,2026))
    parade('ParadeWorks',N.construction,2026,None,'D19 D20 D16 D17',(2026,))
    entry('library','Cooperative',N.old_shop,195.75,1285.8,17.27,1959,1974,'C01 M19 M20 D27 D28',(1959,1966))
    entry('library','WiderShop',N.wide_shop,190.6,1286.8,16.96,1974,2009,'C01 M21 D29 D21 D22',(1974,2007))
    entry('library','GarageRow',N.garage_row,197.57,1249.32,16.94,1966,2009,'D28 D29 D21 D22',(1966,1974,2007))
    entry('library','PublicConveniences',N.conveniences,215.45,1264.7,16.75,1974,2009,'D29 D22',(1974,))
    entry('library','AdviceBuilding',C.advice,236.6,1215.9,17.5,2002,None,'C09 C10 M22',(2026,))
    entry('library','SmallWorkshop',C.workshop,225.8,1196.7,-61.8,1986,None,'M22',(2026,))
    entry('library','MarketStore',N.market_store,195.8,1274.1,17.30,2011,None,'D23 D24 D13 D14 D18 M22',(2011,2023),19.555)
    def branch(name,fn,start,refs,seen):
        entry('library',name,fn,255.68,1214.36,17.33,start,None,refs,seen,19.52)
    branch('Library',B.hall,1986,'D07 D08 D10 C09 C12 C17 M22',(1986,2019,2021,2026))
    branch('LibrarySide',B.side,2021,'D08 D10 C11',(2021,))
    branch('EntranceBoard',B.fittings,2019,'C12 C17 D12',(2026,))
    branch('RoofPanels',B.solar,2022,'D09 D10 D11 C13 C14',(2022,))
    # Roof observations and office plan share one reference grid.
    def oak(key,fn,start,end,refs,seen):
        entry('oakwood',key,fn,221.33,1351.62,19.2,start,end,refs,seen,19.21)
    oak('OakwoodCentre',Oak.oakwood,2004,None,'C20 C21 C22 P14 M22 D61 K34 K35 K36 K39 K40',(2025,2026))
    oak('AlanCornish',Oak.theatre,2016,None,'C24 P14 K39',(2016,2025))
    # The 2002 file concerns a proposal. Umbrellas are in the May
    # 2025 photo, but the 2025 model shows the change by December.
    # Their appearance in earlier years is explicitly illustrative.
    oak('CafeParasols',Oak.umbrellas,2004,2025,'P14',())
    oak('OakwoodBeds',Oak.verge,2025,None,'K40 P14 J45 D61',(2025,))
    oak('CafeCover',Oak.pergola,2025,None,'C27 C28 C22 K37 K38 K39',(2025,2026))
    entry('oakwood','CoronationHall',Memorial.coronation,346,1386,20.5,1956,None,'C19 M19 M20 M21 P13 K41 K42 D61',(1959,1966,1974,2014),18.56)
    entry('oakwood','HallShutters',Memorial.hall_details,346,1386,20.5,2014,None,'P13 K42 K41',(2014,2026),18.56)
    entry('oakwood','MemorialCourts',Memorial.courts,187.42,1436.82,15.22,1932,1959,'M06 M27 M19',(1932,),18.73)
    entry('oakwood','GroundHut',Memorial.range_house,340.23,1361.8,20.71,1932,1956,'L06 M06 M27 C19',(1932,))
    entry('oakwood','HallBoard',Memorial.roadside,350.18,1346.07,15.5,2014,None,'P13 M21',(2014,))
    entry('oakwood','WarMemorial',Memorial.cenotaph,298.86,1342.05,10.34,2014,None,'K43 K44 K45 K46 K47 K51 M22',(2014,2021,2022),18.99)
    entry('oakwood','MemorialGates',Memorial.gates,324.03,1344.54,84.44,2014,None,'K43 K48 C18 L11',(2014,2018),18.27)
    entry('oakwood','GateHelmet',Memorial.helm,324.03,1344.54,84.44,2018,None,'K48 C18 L11',(2018,),18.27)
    entry('oakwood','ParkPanels',Memorial.panels,300.16,1334.83,10.34,2018,None,'K49 K51 C18',(2018,2022),18.92)
    entry('oakwood','ParkPoles',Memorial.poles,300.16,1334.83,10.34,2018,None,'K50 K51',(2021,),18.92)
    entry('oakwood','SkatePark',Woodford.skate,234.32,1452.58,178.4,2011,None,'K52 K53 K54 K55 D61',(2011,2022,2026),18.57)
    entry('oakwood','SpiralSlide',Woodford.tower,206.83,1443.61,73.1,2022,None,'K54 K55 K56 K57 C18',(2022,2026),18.7)
    entry('oakwood','ParkPlay',Woodford.play,206.83,1443.61,17.5,2022,None,'K54 K57 K58 C18',(2022,2026),18.73)

    # Use one house and two principal sides of the earlier farm court.
    for key,fn in [('StudHouse',Stud.house),('FarmCourt',Stud.stable_court)]:
        entry('fields',key,fn,1244,-356.4,34.4,1871,1973,'M01 M02 M05 M18 V12 V13 V16 V18',(1871,1898,1932,1950,1959),4.12)
    entry('fields','FarmSheds',Stud.farm_sheds,1244,-356.4,34.4,1871,1950,'M01 M02 M05 V12 V13 V14',(1898,1932),4.12)
    entry('fields','StudSheds',Stud.stud,1244,-356.4,34.4,1950,1973,'V15 V16 V17 V18 V19 M18',(1950,1959),4.12)
    entry('fields','Pheasantry',Stud.pheasantry,1177.23,-261.8,29.62,1950,1973,'M18 H04 H05 V16',(1950,1959),4.12)
    entry('bridge','RiverPunt',I.punt,552.53,-455.19,61.5,1932,1939,'V23 B03 M05',(),2.365)
    # Stable ranges and separate parts lost before the 1967–68 revision.
    def farm(key,fn,x,y,a,start,end,z):
        entry('fields',key,fn,x,y,a,start,end,'M01 M02 M03 M05 M14 R04 R19 L01',tuple(y for y in (1898,1910,1932,1967) if start<=y<end),z)
    farm('ColemansFarm',Moor.farmhouse,1277.48,482.10,-16.65,1871,1970,4.52)
    farm('WestCartShed',Moor.long_barn,1257.6,450.8,-58.6,1871,1970,4.44)
    farm('CrossBarn',Moor.cross_range,1297.4,423.65,1.49,1871,1970,4.78)
    farm('FarmWings',Moor.wings,1297.4,423.65,1.49,1871,1967,4.78)
    entry('fields','MoorWorks',Moor.works,1313,397,0,1967,1979,'M14 L01 T20',(1967,1968),4.87)
    entry('fields','SandBelt',Moor.belt,1378,477.5,0,1967,1979,'M14 L01',(1967,1968),4.87)
    entry('fields','MeadowBridge',Park.bridge,1504.86,41.46,-21.414,1995,None,'V01 V02 V07 T19 M22 D61',(2009,2020),3.395)

    entry('fields','BaderBridge',Bader.road,991.42,-45.5,61.5,1995,None,'M22 V05 V06 V11 J40 D61',(2014,),0)
    entry('fields','WoodenSteps',Bader.wooden,911.15,-70.8,128.49,1995,None,'M22 T19 J39 J40 J41 J42 D61',(2014,),0)

def kit(create):
    trains.stock(create)
    for group,n,f in [
        ('Furniture','TealDrake',partial(W.teal,male=True)),
        ('Furniture','Motorcycle',Fuel.bike),('Furniture','TealDuck',W.teal),('Furniture','BayHorse',Stud.horse),
        ('Furniture','Kingcups',I.kingcups),
        ('Furniture','GreatCrestedGrebe',W.grebe),('Furniture','ReedNest',W.nest),
        ('Furniture','GrassTuft',W.tuft),('Furniture','GrazingCow',W.grazer),
        ('Furniture','FieldRail',Park.field_rail),('Furniture','MeadowGate',Park.gate),('Furniture','ViewBench',Park.seat),
        ('Furniture','PlankWalk',Park.boardwalk),('Furniture','Pylon',Moor.pylon),
        ('Trees','RiverSedge',partial(H.marginal,kind='sedge')),
        ('Trees','RiverRush',partial(H.marginal,kind='rush')),
        ('Trees','RiverShingle',partial(H.marginal,kind='shingle')),
        ('Trees','GardenBorder',border),
        ('Furniture','PathLight',Green.lamp),('Furniture','GateBrick',Green.pier),
        ('Furniture','GardenEdge',Green.wall),
        ('Houses','RedEntry',partial(Green.glazed_entry,red=True)),
        ('Houses','CharcoalEntry',partial(Green.glazed_entry,red=False)),
        ('Furniture','LakeReeds',W.reeds),('Furniture','Cart',U.cart),
        ('Furniture','Hedge',H.bush),('Furniture','Fence',H.rail),
        ('Furniture','ParkLight',H.park_light),('Furniture','Lamp',H.lamp),('Furniture','Signal',T.signal),
        ('Transport','Pier',T.pier),

        ('Transport','TallLamp',D.lamps),('Transport','TwinLamp',partial(D.lamps,twin=True)),
        ('Transport','SignalArm',D.arm),('Transport','KeepLeft',D.whitearrow),
        ('Transport','Refuge',D.refuge),('Transport','WarningPlate',D.warning),
        ('Transport','BlueDirections',D.direction),
        ('Transport','TrafficLights',D.traffic),('Transport','CrossingRail',D.guardrail),
        ('Transport','BusStop',D.bus_marker),
        ('Transport','LoddonBus',partial(route500,early=True)),
        ('Transport','TownBus',route500),
        ('Transport','Goldline',goldline),('Transport','Flatbed',flatbed),
        ('Furniture','RiverLamp',Fly.twin),
        ('Furniture','RiverPost',Fly.stump),('Furniture','RiverMast',Fly.pole),
        ('Furniture','TenLimit',Fly.ten),('Furniture','ShelterBoard',Fly.board),
        ('Furniture','Flagpole',Fly.marker),
        ('Furniture','RiverBlock',Fly.blocks),
        ('Furniture','PlayFenceWest',lambda b:Q.fence(b,20.5,14.05,2.2,1.42)),
        ('Furniture','PlayFenceEast',lambda b:Q.fence(b,17.45,13.25,2.9,2.65)),
        ('Furniture','PlanterBench',Q.planters),
        ('Furniture','BasketLamp',Z.lamp),
        ('Furniture','PrecinctLamp',partial(Z.lamp,baskets=False)),
        ('Furniture','TownPlanter',Z.street_planter),
        ('Furniture','TownPost',Z.bollard),
        ('Furniture','TownSeat',lambda b:Z.bench_arc(b,0,0,0)),
        ('Furniture','TownRack',lambda b:Z.racks(b,0,0,0,4)),
        ('Furniture','Bench',lambda b:L.bench(b,0,0))]:
        create(group,n,f,1)
    for style in ('Motor','Saloon','Estate','Tourer','Car'):
        for suffix,lod in [('',0),('Detail',2)]:
            create('Transport',style+suffix,partial(vehicle,style=style),lod)
    for lod in range(3):
        for n in range(10):
            create('Trees',f'Oak{n}_{lod}',partial(H.tree,n=n),lod)
        for t in H.DIM:
            for n in range(1 if t=='shed' else 10):
                create('Houses',f'{t}{n}_{lod}',partial(H.dwelling,ty=t,n=n),lod)
