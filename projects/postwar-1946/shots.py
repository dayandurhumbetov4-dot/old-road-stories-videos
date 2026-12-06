STY=("Single full-bleed hand-painted graphic novel illustration (one image, not a comic page, no panels, no border, no frame, no margin), "
 "full color, warm muted sepia, cream, rust, teal and olive 1940s Americana palette, bold ink outlines, subtle halftone texture, cinematic lighting, wide 16:9 composition "
 "filling the whole image edge to edge, strong foreground and distant background for depth, historically accurate 1940s American clothes and buildings, "
 "no text, no letters, no numbers, no license plates, no signs, no banners, no flags, no logos, no badges, no posters. Scene: ")
END=" Anatomically correct people with one head, two arms and two legs each, every face natural, clearly separate from objects and from each other."
F46="a 1946 Ford two-door sedan (rounded early-1940s American sedan, long rounded hood, wide grille of three horizontal chrome bars, two round headlights set into separate bulging front fenders, separate rounded rear fenders, running boards, chrome bumpers, plain smooth body with no badges, no emblems and no lettering)"
F42=F46.replace("a 1946 Ford two-door sedan","a 1942 Ford two-door sedan").replace("wide grille of three horizontal chrome bars","tall grille of thin vertical bars")
OLD="rounded early-1940s American sedans with separate bulging fenders, running boards and chrome bumpers, plain bodies with no badges and no lettering"
ST="a 1947 Studebaker Champion Starlight coupe (long low smooth late-1940s car, front fenders flowing into the body sides, short low front with a small chrome grille, a large curved wraparound rear window, two-tone cream and green paint, plain body with no badges and no lettering)"
KF="a 1947 Kaiser four-door sedan (smooth flat slab-sided late-1940s sedan with no separate fenders, low wide chrome grille, round headlights in the front corners, dark maroon paint, plain body with no badges and no lettering)"
PO="a 1946 Soviet GAZ-M20 Pobeda sedan (rounded smooth fastback four-door car with a sloping back and no separate trunk, fenders built into the body sides, short chrome horizontal-bar grille, round headlights set into the front, dark green paint, no badges and no lettering)"
F49="a 1949 Ford two-door sedan (low smooth slab-sided 1949 car with flat sides and no separate fenders, a horizontal chrome grille bar with a round chrome spinner in the middle, round headlights in the front corners, pale green paint, plain body with no badges and no lettering)"
TU="a 1948 Tucker sedan (low wide streamlined fastback car, three round headlights in the front with one in the middle, maroon paint, plain body with no badges and no lettering)"
MA="an old rusty black 1930 Ford Model A sedan (small tall boxy car, tall narrow radiator, two separate round headlights, spoked wheels, plain body with no badges)"
PARK=", parked, empty with nobody inside"
DRV=", one driver visible behind the windshield sitting directly behind the single steering wheel"
NV=", no cars, no trucks, no vehicles, no trains"
IN=", indoors"
ONE=", only one person"
IMG={
# P0 hook
'z01':f"a young American man in a 1946 double-breasted suit and fedora walking through the open glass doors of a bright 1940s car showroom, polished floor, big windows, seen from behind{IN}",
'z02':f"{F46}{PARK}, seen from the front in the middle of a bright 1940s car showroom under warm lights, polished checkered floor, big windows behind",
'z03':f"close view of a young American man in a 1946 suit and fedora frowning in confusion, rubbing his chin, warm showroom lights behind him{IN}{ONE}{NV}",
'z04':f"{F42}{PARK}, seen from the front on a snowy small-town American street in winter 1942, brick shops behind, dark sky",
'z05':f"two {OLD} parked side by side with about two meters of space between them, not touching, both seen from the front, identical shapes, one dark blue and one maroon, under a streetlamp at dusk, empty with nobody inside",
# P1
'a01':f"a sunny 1946 American main street with several car dealership buildings with big glass windows, a few {OLD} parked along the curb, people in hats walking, seen from far away",
'a02':"a vast 1943 American war factory hall with long rows of big radial aircraft engines on stands, workers in overalls, overhead cranes, bright lights, no vehicles"+IN,
'a03':"a column of three olive drab M4 Sherman tanks rolling toward the viewer out of a huge brick factory gate in Detroit, seen from the front, about five meters between each tank, smoke and dust",
'a04':"a wooden detective desk under a green lamp at night with a magnifying glass, scattered old black and white photographs of rounded 1940s cars, a coffee cup, pencil, no writing anywhere"+IN,
'a05':"a huge old car factory with smokestacks on the far bank of a wide Russian river at sunset, a river barge, golden light, seen from far away"+NV,
# P2 clue one
'a06':"aerial view of the enormous Ford River Rouge factory complex in Michigan on a cold February day in 1942, many smokestacks with smoke, snow on the roofs, railway lines, docks",
'a07':f"inside a 1942 car factory, a group of workers in caps and overalls standing in a half circle a few meters around a single black {F42.replace('a 1942 Ford two-door sedan','1942 Ford sedan')}{PARK}, at the end of an assembly line, overhead lights",
'a08':"a long empty silent car assembly line inside a dark 1942 factory, empty hanging hooks and conveyors, dust in the light beams from high windows, no cars, no people"+IN,
# P3
'a09':f"close view of the front of a 1942 American sedan whose grille bars and trim are painted dark grey instead of chrome, rounded fender and round headlight, parked in a factory yard{PARK}",
'a10':"a rubber tree plantation in 1940s Southeast Asia, long straight rows of tall rubber trees with small cups tied to the trunks collecting white latex, morning mist, jungle hills behind, nobody"+NV,
'a11':"a tall stack of old black car tires behind a chain-link fence in a 1942 American town yard, a guard in a cap standing beside it, grey sky"+NV,
# P4
'a12':"a huge 1943 factory hall where olive drab Sherman tanks stand in a long line being assembled, about four meters between each tank, workers on platforms, sparks from welding, overhead cranes"+IN,
'a13':"a column of four olive drab 1940s Willys army jeeps driving toward the viewer on a dirt road, about five meters between each jeep, each jeep with one driver behind its single steering wheel, plain hood with only a white star, dust",
'a14':"a big four-engine bomber aircraft frame being assembled inside an enormous 1943 factory hall, seen from far away, scaffolding, tiny workers, bright lights"+IN,
# P5
'a15':"a 1940s car designer in a white shirt and tie drawing a side view sketch of a rounded car on a large drafting table, pencils, desk lamp, the drawing made only of lines with no text"+IN+ONE+NV,
'a16':"a full-size clay model of a rounded 1940s car body standing on a wooden platform in a design studio, two sculptors in white coats smoothing its surface with tools, bright studio lights"+IN,
'a17':"a gigantic steel stamping press in a 1940s car body plant, a huge steel die block hanging above a flat steel sheet, a worker in overalls standing beside it for scale, sparks, dim light"+IN+NV,
'a18':"a dusty warehouse full of enormous steel stamping dies covered with grey canvas tarps, light beams from high windows, cobwebs, nobody"+IN+NV,
# P6 clue two
'b01':f"a quiet 1945 American suburban street with old trees and wooden houses, a few old {OLD} parked along the curb, autumn leaves, nobody inside the cars",
'b02':f"a 1940s country doctor in a long coat holding a black leather bag, standing next to his old dark sedan{PARK}, the sedan seen from the front, farmhouse behind, morning",
'b03':"a 1940s gas station attendant in a white cap and uniform standing beside a tall glass-topped gasoline pump, the pump with no writing, small station building behind, dusk"+ONE+NV,
# P7
'b04':f"{MA}{PARK}, seen from the front beside a weathered wooden barn on a 1945 farm, chickens, dry grass",
'b05':f"a middle-aged man in rolled shirt sleeves standing beside an old 1930s car with its hood open, tying a piece of wire around the engine, tools on the ground, small garage, evening{ONE}",
'b06':"hundreds of American soldiers in uniform crowding the deck of a big grey troop ship arriving in New York harbor in 1945, the skyline behind, cheering, seen from far away",
'b07':"a young American couple just married walking down the steps of a small white wooden church in 1946, she in a white dress, he in an army uniform, friends throwing rice, sunny"+NV,
# P8 commentary
'b08':"four Detroit auto executives in 1940s suits sitting around a long dark boardroom table, cigarette smoke, tall windows with factory smokestacks outside, serious faces"+IN+NV,
'b09':"a long line of people in 1940s coats and hats waiting along the sidewalk outside a car dealership with big glass windows, morning, seen from far away"+NV,
'b10':"a factory worker in overalls pulling a grey canvas tarp off an enormous steel stamping die in a dusty warehouse, dust flying in a sunbeam"+IN+ONE+NV,
'b11':"a factory worker in overalls carrying one shiny chrome car grille made of three wide horizontal bars across a factory floor, other workers behind, overhead lights"+IN+NV,
# P9
'b12':"a 1940s car salesman in a striped suit sitting behind a desk taking a thick envelope from a young customer in a fedora, both hands clearly visible, small office, venetian blinds"+IN+NV,
'b13':f"a crowd of men, women and children pressing close to the big glass window of a car showroom at night, looking in at one {F46}{PARK}, glowing showroom lights, seen from behind the crowd",
'b14':f"a 1946 American used car lot with a row of four {OLD} parked side by side, about two meters of space between them, light bulbs on wires above, two men in hats talking beside the lot, evening, nobody inside the cars",
'b15':f"a proud young family, father in a suit, mother in a 1940s dress and a little boy, standing beside their {F46}{PARK}, the car seen from the front, in front of a small white house, sunny afternoon",
# P10 clue three
'c01':f"a white {F46.replace('a 1946 Ford two-door sedan','1946 Ford two-door sedan')} driving slowly out of a factory door toward the viewer, seen from the front{DRV}, workers in caps clapping on both sides a few meters away, summer light",
'c02':f"the White House in Washington on a summer day in 1945, green lawn, trees, a white {F46.replace('a 1946 Ford two-door sedan','1946 Ford two-door sedan')}{PARK}, on the driveway seen from far away",
'c03':"grey American warships on a rough Pacific ocean in 1945, smoke on the horizon, dark clouds, seen from far away, nobody visible"+NV,
# P11
'c04':f"close view of the front of a parked {F46}{PARK}, chrome horizontal grille bars shining, round headlights, sunny street, seen slightly from the side",
'c05':"a 1940s flathead V-8 car engine on a wooden factory stand, polished, spark plug wires, carburetor on top, warm lamp light, nobody"+IN,
'c06':f"a row of five brand-new {OLD} parked side by side in a factory lot, about two meters between each car, all seen from the front, summer 1946, empty with nobody inside",
# P12
'c07':f"a 1946 car assembly line inside a factory, a line of rounded early-1940s car bodies with no wheels yet on a slow conveyor, about three meters apart, workers in overalls bolting parts, overhead lights, no one inside the cars",
'c08':"a worried factory manager in a 1940s suit and hat standing alone on an empty concrete factory lot at dusk, hands in his pockets, the silent factory behind"+ONE+NV,
'c09':"a stack of unfinished bare steel car body shells without wheels, windows or paint piled in a quiet factory corner, dust, dim light, nobody"+IN,
# P13 clue four
'c10':"hundreds of 1940s auto workers in winter coats and caps marching in a picket line along a snowy road outside a huge factory, steam breath, seen from far away, their hands empty, no signs"+NV,
'c11':"a 1940s union leader with red hair in a suit speaking into a big old microphone on a wooden stage to a large crowd of workers in caps, lights, seen from the side"+IN+NV,
'c12':"an empty snow-covered factory parking lot in winter, the huge silent factory behind with no smoke from its chimneys, grey sky, nobody"+NV,
# P14
'c13':"a quiet car body plant where a row of bare rounded 1940s car bodies stand without any windshield glass, empty window openings, dim light, nobody"+IN,
'c14':"a cold dark steel mill with silent furnaces and no fire, a few workers in coats walking out of the big doors, winter 1946"+NV,
'c15':"a group of 1940s coal miners in helmets with lamps and dirty faces walking out of a mine entrance in daylight, carrying lunch pails, hills behind"+NV,
# P15 commentary
'c16':"a government clerk in a 1940s suit and round glasses sitting at a desk with tall stacks of paper files and ledgers, filing cabinets behind, Washington office"+IN+ONE+NV,
'c17':"a Detroit car executive in a vest working late at night at his desk, studying large car drawings made only of lines, desk lamp, the city lights through the window behind"+IN+ONE+NV,
'c18':"large stacks of flat grey steel sheets in a factory storage yard, a crane above, winter light, nobody"+NV,
# P16
'c19':"the Detroit skyline at sunrise across the river in 1946, factory smokestacks, steel bridge, golden light, calm water"+NV,
'c20':"a 1940s design studio, a car shape hidden completely under a big white sheet on a platform, a designer in a white shirt holding the corner of the sheet about to pull it off, dramatic light"+IN+ONE,
# P17 clue five
'd01':"a big red brick 1940s car factory in South Bend, Indiana on a spring morning, tall chimney, workers walking in, trees, seen from far away"+NV,
'd02':"two 1940s designers in white shirts standing beside a small clay scale model of a long low smooth car on a table in a design studio, drawings of cars on the wall made only of lines, lamp light"+IN,
'd03':f"a grand 1940s hotel ballroom with chandeliers, an elegant crowd in suits and dresses standing a few meters back around {ST}{PARK}, on a low stage under spotlights, seen from far away",
# P18
'd04':f"{ST}{PARK}, seen from the front on a sunny 1946 American town street, trees and shops behind",
'd05':f"a group of 1946 townspeople in hats on a sidewalk laughing and pointing at {ST}{PARK}, a few meters away from them, sunny street",
'd06':f"{ST} driving toward the viewer on a country highway, seen from the front{DRV}, green fields and telephone poles, summer",
'd07':"a long line of smiling people in 1940s coats and hats waiting along a sidewalk outside a car dealership, morning sun, seen from far away"+NV,
# P19
'd08':"the gigantic Willow Run factory in Michigan in 1946, an enormous long low windowed building stretching to the horizon, empty parking areas, cloudy sky, seen from far away"+NV,
'd09':f"{KF}{PARK}, seen from the front in front of a huge low factory building, 1946",
'd10':f"inside a huge 1946 factory, a line of smooth slab-sided late-1940s sedans with no separate fenders slowly moving on an assembly line, about three meters between each car, workers in overalls, nobody inside the cars, overhead lights",
'd11':f"{TU}{PARK}, seen from the front under spotlights in a dark 1947 hall, its middle headlight glowing",
# P20
'd12':"a huge 1946 Soviet car factory on the Volga river in winter, long brick buildings with saw-tooth roofs, smokestacks, workers in fur hats walking, snow"+NV,
'd13':f"{PO}{PARK}, seen from the front in the snowy yard of a 1946 Soviet factory, workers in fur hats standing a few meters away looking at it",
'd14':"a big brick factory at night under an air raid in 1943, searchlight beams in the dark sky, orange explosions and fires among the buildings, smoke, seen from far away"+NV,
'd15':f"{PO} driving toward the viewer on a snowy 1946 Russian street, seen from the front{DRV}, old buildings, church domes far away",
# P21 commentary
'd16':"a ruined Soviet city in 1946, broken brick buildings, people in coats clearing rubble, grey sky"+NV,
'd17':f"a peaceful sunny 1946 American suburb street with neat white houses, green lawns and trees, a few {OLD} parked in driveways, nobody inside the cars, children playing far away",
'd18':f"three Soviet officials in long 1940s coats and hats standing a few meters in front of {PO}{PARK}, seen from the front, looking at it, factory yard, winter",
# P22 answer
'e01':"the same wooden detective desk under a green lamp at night, five old black and white photographs of rounded 1940s cars laid out in a neat row, a magnifying glass on top, no writing anywhere"+IN,
'e02':"an empty frozen 1942 car assembly line covered with dust and frost, hooks hanging still, cold blue light through high windows, no cars, nobody"+IN,
# P23
'e03':"a twin-engine 1940s Lockheed P-38 Lightning fighter plane with twin tail booms flying over white clouds in a blue sky, plain silver plane with no markings, seen from the side",
'e04':"a 1940s car designer in a white shirt drawing small tail fins on a large side view sketch of a long car, pencil lines only, a small model airplane with twin booms on his desk, lamp light"+IN+ONE+NV,
'e05':"a long low smooth dark blue late-1940s American sedan with fenders built into its body, parked, seen from the front in front of a small brick dealership at dusk, empty with nobody inside, plain body with no badges",
# P24
'e06':"the facade of a grand Art Deco hotel in New York City at night in June 1948, warm lights, crowds of people in suits and dresses on the sidewalk, seen from far away"+NV,
'e07':f"{F49}{PARK}, seen from the front on a stage under spotlights in a grand hotel hall, a crowd in suits standing a few meters back",
'e08':f"{F49} driving toward the viewer on a sunny 1949 American highway, seen from the front{DRV}, desert hills and telephone poles",
# P25
'e09':"aerial view of a vast 1949 factory parking lot completely filled with hundreds of new cars in long neat rows, factory buildings behind, sunny, seen from high above",
'e10':f"{F46.replace('a 1946 Ford','an old 1946 Ford')} and {F49} parked a few meters apart on the same street under a glowing streetlamp at dusk, both seen from the front, not touching, empty with nobody inside",
# P26
'e11':f"{F46}{PARK}, seen from the front at a sunny modern classic car show on green grass, a few visitors standing a few meters away looking at it",
'e12':"a single curved rounded car fender made of bare steel lying on a wooden workbench in a quiet workshop, warm sunset light through a window, tools hanging on the wall, nobody"+IN+NV,
'e13':"a long empty two-lane American highway stretching to the horizon across golden plains at sunset, telephone poles, dramatic clouds"+NV,
# P27
'e14':f"a long line of big early-1970s American cars waiting at a gas station at night, seen from far away, gas station lights glowing, about two meters between each car, nobody outside",
'a19':f"a row of four 1942 American sedans with dark painted trim instead of chrome parked side by side in a snowy factory yard, about two meters between each car, seen from the front from far away, empty with nobody inside",
'a20':"two women war workers in overalls and headscarves riveting a large silver aircraft wing panel in a bright 1943 factory, other workers behind"+IN+NV,
'a21':"a long freight train of flatcars loaded with olive drab army trucks leaving a huge factory, seen from far away, smoke, winter 1943",
'b16':f"a long freight train of open flatcars loaded with rounded 1940s sedans pulling away from a car factory, seen from far away, summer 1946, nobody inside the cars",
'c21':"an empty 1940s car design studio at dawn, large car sketches made only of lines pinned to the wall, drafting tables, sunlight through tall windows, nobody"+IN+NV,
'd19':"the Kremlin towers and walls in Moscow on a winter evening in 1946, snow, warm lights in windows, seen from far away across a frozen river"+NV,
'd20':f"a 1946 American car salesman in a suit shaking hands with a happy young couple in a bright showroom, a rounded 1940s sedan parked behind them, nobody inside the car"+IN,
'e15':"a row of five old chrome car grilles of different 1940s designs leaning against a wooden workshop wall, warm light, nobody"+IN+NV,
'e16':f"a busy 1946 American downtown street at dusk, people in hats and coats walking, a few {OLD} parked along the curb, neon-less plain buildings with lit windows, nobody inside the cars",
'e17':"aerial view of a new 1949 American four-lane highway winding through green hills with many small cars on it, sunny, seen from high above",
'e18':"an old man in a flat cap and glasses smiling as he looks at a shiny rounded 1940s sedan parked on grass at a classic car show, seen from the side, sunny"+ONE,
'e19':"an empty 1970s gas station at dawn with a chain across the driveway and old pumps, nobody, no cars"+NV,
}
I=lambda n:('img',n)
S=lambda n,l,s='':('stat',n,l,s)
T=lambda t,s='':('title',t,s)
M=lambda m:('map',m)
C=lambda d:('info',d)
P={
0:[I('z01'),I('z02'),I('z03'),I('z04'),I('z05')],
1:[I('a01'),I('a02'),I('a03'),T('WHY EVERY 1946 CAR','LOOKED LIKE A 1942 CAR'),I('a04'),I('a05')],
2:[T('CLUE ONE','THE FROZEN LINE'),I('a06'),S('FEB 10, 1942','THE LAST CIVILIAN FORD','"FOR THE DURATION"'),I('a07'),I('a08')],
3:[I('a09'),I('a19'),I('a10'),M('rubber'),I('a11')],
4:[C({"k":"bars","title":"FORD CARS BUILT","unit":"","items":[["1941",691455],["1942",160432]],"note":"ALMOST ALL OF 1942 BEFORE FEBRUARY 10"}),I('a12'),I('a20'),I('a13'),I('a14'),I('a21')],
5:[I('a15'),I('a16'),S('~3 YEARS','FROM FIRST SKETCH TO SHOWROOM','A 1940s CAR'),I('a17'),I('a18')],
6:[T('CLUE TWO','THE HUNGRY COUNTRY'),I('b01'),I('b02'),S('35 MPH','THE NATIONAL "VICTORY SPEED"','FROM 1942'),I('b03')],
7:[S('26,000,000','CARS STILL ON THE ROAD','AUGUST 1945 · MOST OF THEM WORN OUT'),I('b04'),I('b05'),C({"k":"bars","title":"HOUSEHOLDS WITH A CAR","unit":"%","items":[["1941",88],["1945",73]],"note":"SOURCE: NATIONAL WWII MUSEUM"}),I('b06'),I('b07')],
8:[I('b08'),I('b09'),I('b10'),I('b11'),I('b16')],
9:[I('b12'),I('b13'),I('b14'),I('b15')],
10:[T('CLUE THREE','THE FIRST POSTWAR CAR'),I('c01'),I('c02'),I('c03')],
11:[C({"k":"compare","title":"1942 FORD vs 1946 FORD","left":"1942","right":"1946","rows":[["Body","pre-war","the same"],["Grille","vertical bars","horizontal bars"],["V-8 power","90 hp","100 hp"],["Designed","1940–41","1940–41"]]}),I('c04'),I('c05'),I('c06')],
12:[I('c07'),S('75,000','CARS HOPED FOR IN JANUARY 1946','= ALL OF 1945'),I('c08'),I('c09')],
13:[T('CLUE FOUR','THE STRIKES'),I('c10'),I('c11'),S('113 DAYS','THE GENERAL MOTORS STRIKE','320,000 WORKERS · NOV 1945 – MAR 1946'),I('c12')],
14:[C({"k":"timeline","title":"THE JAMMED MACHINE","items":[["NOV 1945","GM strike begins"],["JAN 1946","Steel strike"],["MAR 1946","GM strike ends"],["APR 1946","Coal strike"]]}),I('c13'),I('c14'),I('c15')],
15:[I('c16'),I('c17'),C({"k":"quote","text":"Why pour millions into new dies when the price you could charge was frozen in 1942?","who":"OLD ROAD STORIES · OUR VIEW"}),I('c18')],
16:[I('c19'),I('c21'),I('c20')],
17:[T('CLUE FIVE','THE GAMBLERS'),M('makers'),I('d01'),I('d02'),I('d03')],
18:[I('d04'),I('d05'),I('d06'),I('d07')],
19:[I('d08'),I('d09'),I('d10'),S('~50','TUCKER 48s EVER BUILT','CHICAGO · 1947–1948'),I('d11')],
20:[M('gorky'),I('d12'),I('d13'),I('d14'),I('d15')],
21:[C({"k":"compare","title":"TWO CARS OF 1946","left":"FORD · USA","right":"POBEDA · USSR","rows":[["Fenders","separate","built into body"],["Shape drawn","1940–41","1943–44"],["Mass production","July 1945","1947"],["Who decided","the buyers","Moscow"]]}),I('d16'),I('d19'),I('d17'),I('d20'),I('d18')],
22:[T('THE ANSWER','FIVE CLUES · ONE REASON'),I('e01'),I('e15'),C({"k":"timeline","title":"FROM FROZEN TO NEW","items":[["FEB 1942","Car line stops"],["JUL 1945","First postwar Ford"],["APR 1946","New Studebaker"],["JUN 1948","1949 Ford unveiled"]]}),I('e02'),I('e16')],
23:[I('e03'),I('e04'),I('e05')],
24:[I('e06'),I('e07'),S('1,118,308','1949 FORDS BUILT','THE CAR THAT SAVED THE COMPANY'),I('e08')],
25:[S('5,000,000','PASSENGER CARS BUILT IN 1949','MORE THAN EVER BEFORE'),I('e09'),I('e17'),I('e10')],
26:[I('e11'),I('e18'),I('e12'),I('e13')],
27:[I('e14'),I('e19'),('end',)],
}
used=[x[1] for v in P.values() for x in v if x[0]=='img']
assert len(used)==len(set(used)) and set(used)==set(IMG), (set(IMG)^set(used))
