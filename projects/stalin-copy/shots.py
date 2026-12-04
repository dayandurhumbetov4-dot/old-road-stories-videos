STY=("Single full-bleed hand-painted graphic novel illustration (one image, not a comic page, no panels, no border, no frame, no margin), "
 "full color, muted sepia, olive, rust and cream palette, bold ink outlines, subtle halftone texture, cinematic lighting, wide 16:9 composition "
 "filling the whole image edge to edge, strong foreground and distant background for depth, historically accurate period vehicles, clothes and buildings, "
 "no text, no letters, no numbers, no license plates, no signs, no banners, no flags, no logos, no badges. Scene: ")
END=" Anatomically correct people with one head, two arms and two legs each, clearly separate from vehicles and from each other."
MA="a black 1930 Ford Model A two-door sedan (small tall boxy 1930 car, tall narrow vertical radiator with a thin chrome shell, two separate round headlights, upright flat windshield, separate curved black fenders, running boards, spoked wheels, plain body with no badges and no lettering)"
GA=MA.replace("a black 1930 Ford Model A","a dark green 1932 Soviet GAZ-A (exact copy of the Ford Model A)").replace("separate curved black fenders","separate curved fenders")
AA="a small 1930s GAZ-AA one-and-a-half-ton truck (copy of the Ford Model AA: tall narrow vertical radiator, two round headlights, separate curved front fenders, small closed two-door cab, flat open wooden cargo bed with low wooden sides, dark green paint, plain hood with no lettering)"
EM="a black 1936 GAZ-M1 Emka four-door sedan (1930s rounded sedan, sloping V-shaped grille with thin vertical bars, long hood with side louvers, two round headlights on short stalks beside the grille, separate flowing front fenders and running boards, spare wheel on the back, plain body with no badges)"
PK="a long black 1942 Packard Super Eight limousine (very long hood, tall narrow pointed chrome grille with vertical bars, headlights built into wide flowing front fenders, heavy chrome bumpers, black paint, plain body with no badges and no lettering)"
ZS=PK.replace("a long black 1942 Packard Super Eight limousine (","a long black 1946 Soviet ZIS-110 limousine (copy of a 1942 Packard: ")
Z101="a long black 1936 Soviet ZIS-101 limousine (large rounded 1930s American-style limousine, tall narrow chrome grille with vertical bars, big round headlights beside the grille, flowing separate fenders, black paint, no badges and no lettering)"
CH="a 1942 Chevrolet army truck (rounded hood, vertical-bar grille, round headlights on top of the front fenders, closed cab, canvas-covered cargo bed, olive drab, plain hood with no lettering)"
PO="a 1946 GAZ-M20 Pobeda sedan (rounded smooth fastback four-door car with a sloping back and no separate trunk, short chrome horizontal-bar grille, round headlights set into the front fenders, dark green paint, no badges and no lettering)"
MO="a small 1947 Moskvich 400 sedan (copy of the 1938 Opel Kadett: small rounded 1940s four-door car, narrow vertical-bar grille, round headlights on the fenders, dark blue paint, no badges and no lettering)"
VO="a 1956 GAZ-21 Volga sedan (rounded 1950s four-door sedan, wide chrome grille with vertical teeth, round headlights, chrome bumpers, pale blue paint, no badges and no lettering)"
CK="a long black 1959 GAZ-13 Chaika limousine (long low 1950s American-style luxury sedan, wide chrome grille with fine vertical bars, hooded twin headlights, small rear tailfins, chrome side trim, black paint, no badges and no lettering)"
P55="a 1955 Packard Patrician sedan (long 1950s American luxury sedan, wide chrome grille, hooded headlights, chrome side trim, cream and brown two-tone paint, no badges and no lettering)"
PARK=", parked, empty with nobody inside"
DRV=", one driver visible behind the windshield sitting directly behind the single steering wheel"
IMG={
# P0
'z01':f"{ZS} driving slowly out of tall iron factory gates toward the viewer on a snowy Moscow morning in 1946, seen from the front{DRV}, brick factory buildings and smokestacks behind, snow falling",
'z02':f"low angle close view of the front of {ZS}{PARK}, chrome grille shining, cobblestone street, winter light",
'z03':"a 1940s Detroit skyline seen from across the river at dusk, factory smokestacks with smoke, steel bridges, warm lights",
'z04':"an elderly American industrialist in a 1920s dark suit and hat seen from behind, standing on a balcony looking down at a vast car factory with smokestacks, golden afternoon light",
# P1
'a01':f"a busy 1928 American city street seen from above, crowded with black Ford Model A and Model T cars, streetcar, pedestrians in hats, sunny",
'a02':"a muddy dirt road through a poor 1920s Russian village, wooden log houses, a peasant walking beside a horse pulling a wooden cart, side view, grey sky, birch trees",
# P2
'a03':"a huge Soviet steel mill under construction in 1929, workers on wooden scaffolding, cranes, furnaces glowing, smoke, winter",
'a04':"Soviet officials in 1920s suits standing around a wooden table studying large factory blueprints with only lines and no text, lamp light, cigarette smoke",
'a05':"a Russian factory manager in a 1920s cap reading a thick book at a wooden desk under a green lamp at night, the book cover blank with no text",
'a06':"aerial view of the enormous Ford River Rouge factory complex in Michigan in the late 1920s, many smokestacks, ore ships at the docks, railway lines",
# P3
'a07':"two businessmen in 1929 suits shaking hands across a desk in a wood-paneled Michigan office, a signed contract on the desk with no readable text, window light",
'a08':"tall stacks of wooden crates being loaded by a crane onto a cargo ship at a Detroit river dock in 1929, dock workers in caps, steam",
'a09':"the United States Capitol dome in Washington on a cold grey 1929 morning, bare trees, people in coats and hats walking, old cars far away",
# P4
'a10':"an elderly American industrialist in a 1920s suit and hat seen from behind standing at a tall factory office window, looking at rows of black 1920s cars below, sunset",
'a11':f"Russian village children in caps and coats standing in a group on a dirt road looking at {MA}{PARK} seen from the front, a few meters away from them, log houses behind",
'a12':f"{MA} seen from the front driving toward the viewer on a long country dirt road through Russian fields{DRV}, dust behind it, summer evening",
'a13':"workers in 1929 caps and overalls walking out of a huge brick factory gate in Dearborn at dusk, crowd, smokestacks, warm lights",
# P5
'a14':"wooden crates lashed on the deck of a cargo ship crossing a stormy grey Atlantic Ocean in 1930, big waves, sailors in oilskins",
'a15':f"a 1930 Moscow car assembly hall, a line of black Ford Model A car bodies on a slow conveyor, workers in overalls standing beside the cars bolting on wheels, no one inside the cars, overhead lights",
'a16':"an American foreman in a flat cap and vest showing a young Russian worker how to hold a wrench at a wooden workbench in a 1930 factory, engine parts on the bench",
'a17':f"a row of four black Ford Model A sedans{PARK}, seen from the front, on a snowy 1930 Moscow street, old buildings with onion domes far away",
# P6
'a18':"a vast empty snowy field on the high bank of the Volga river in 1930, American engineers in long coats and fedoras with a surveyor's tripod instrument, river and forest behind",
'a19':"hundreds of Russian peasant workers digging huge factory foundations by hand with shovels and wheelbarrows in winter 1930, steam breath, wooden scaffolding, grey sky",
'a20':"an American architect in a white shirt and vest drawing a huge factory plan at a drafting table at night, desk lamp, rolled drawings, the plan made only of lines with no text",
'a21':"a gigantic tractor factory under construction on the steppe in 1930, steel frames and saw-tooth roofs, cranes, many workers, dust",
# P7
'a22':"a huge new 1932 car factory with long saw-tooth glass roofs on a snowy field beside a river, smokestacks, crowds of workers arriving, January morning",
'a23':f"inside a 1932 factory, {AA} rolling off the end of the assembly line toward the viewer, seen from the front, empty cab, workers standing aside, overhead lights",
'a24':f"{GA}{PARK}, seen from the front at an open factory gate in December snow, workers in fur hats standing a few meters away watching, evening lamps",
# P8
'b01':f"{GA} seen from the front driving toward the viewer on a snowy 1933 Russian town street{DRV}, wooden houses, church domes far away",
'b02':"close view of a 1930s four-cylinder car engine on a wooden workbench, spark plug wires, carburetor, oily tools, warm lamp light",
'b03':"the old city of Gorky on the high bank of the Volga river in the 1930s, churches, wooden houses, a big factory with smokestacks on the far bank, river steamer",
# P9
'b04':"a group of American engineers in 1930s overcoats and fedoras with suitcases stepping off a steam train at a snowy Russian railway station, porters, steam",
'b05':"an American toolmaker in a cap teaching two Soviet workers at a big metal lathe in a 1933 factory, shavings, sparks, lamps",
'b06':"two young American workers, brothers in their twenties, in 1930s work shirts and flat caps standing side by side in a big factory hall, confident, machines behind",
'b07':"a big crowd of 1930s Detroit auto workers in caps and coats gathered outside a factory, a man speaking from a wooden platform, no banners, no signs",
# P10
'b08':"factory workers in padded coats and fur hats walking to a factory through a heavy blizzard at dawn, smokestacks barely visible, deep snow",
'b09':"a long queue of people in winter coats waiting for bread outside a small shop in a 1930s Russian town, snow, grey sky",
'b10':"a 1930s moving car assembly line, workers in overalls struggling to keep up, sparks from welding, chains and hooks overhead, haze",
'b11':"a frustrated Soviet foreman in a cap looking at a broken machine part in his hands in a factory, other workers repairing a machine behind",
# P11
'b12':f"{AA} seen from the front driving toward the viewer on a dirt road loaded with grain sacks{DRV}, wheat fields, summer",
'b13':f"{AA}{PARK}, seen from the front at a construction site with brick piles, workers carrying bricks nearby, a new building rising, 1930s",
'b14':f"two {AA}s seen from behind driving away along a collective farm field road at harvest time, grain in the beds, dust, golden evening",
# P12
'b15':f"{EM} seen from the front driving toward the viewer on a 1936 Moscow street{DRV}, old buildings, pedestrians on the sidewalk",
'b16':"Soviet engineers in white coats in a drafting room studying large technical drawings of a 1930s car body pinned on the wall, the drawings only lines with no text",
'b17':f"{EM}{PARK}, headlights on, at night outside a grim grey government building, wet cobblestones, a single street lamp",
'b18':f"{EM} seen from behind driving away along a muddy country road between birch trees, autumn",
# P13
'b19':"a big 1930s Moscow car factory gate with large brick buildings and smokestacks, workers streaming in, morning, no signs",
'b20':f"{Z101}{PARK}, seen from the front on a 1936 Moscow street with old buildings",
'b21':f"{PK}{PARK}, seen from the front in a dark walled courtyard of an old palace with stone walls, a guard in a greatcoat standing far away by the wall, night",
'b22':f"close low view of the tall pointed chrome grille and headlights of {PK}{PARK}, rain drops, night reflections",
# P14
'b23':f"{PK} seen from the front driving toward the viewer on a wide 1930s American avenue at night{DRV}, city lights, rain reflections",
'b24':f"{PK} seen from behind driving away on a snowy Moscow street at night, old buildings, street lamps",
'b25':f"{PK}{PARK}, seen from the front at the steps of a grand old building, snow, two guards in greatcoats standing far away",
'b26':"dark storm clouds gathering over wide green fields and a wooden village near a forest at dawn in June 1941, ominous",
# P15
'c01':f"a column of {AA}s seen from behind driving away along a dusty road in summer 1941, Soviet soldiers in helmets marching beside them, smoke on the horizon",
'c02':f"burned-out abandoned {AA}s on a roadside in 1941, black smoke, scorched fields, broken wagons",
# P16
'c03':"a frozen lake at night, a long column of small trucks far away crossing the ice with dim headlights, snow blowing, stars, 1941",
'c04':f"{AA} with its cab doors removed, seen from the front driving across a frozen lake at night loaded with flour sacks{DRV}, snow, other trucks far behind",
'c05':"a crack in thick lake ice with dark water, a small truck far in the distance, night, blowing snow",
'c06':"people in heavy winter coats pulling small wooden sleds through a snowy besieged city street in 1941, ruined buildings, grey light",
# P17
'c07':"night bombing of a huge factory, bright explosions and fires, searchlight beams in the sky, smoke, 1943, seen from far away",
'c08':"interior of a burned factory hall after a bombing, broken roof, smoke, twisted steel beams, morning light",
'c09':"workers in padded coats clearing rubble and rebuilding brick factory walls, scaffolding, 1943, determined",
'c10':f"{CH} seen from the front at the end of an assembly line in a 1943 factory, empty cab, workers standing aside, overhead lights",
# P18
'c11':f"a 1944 Moscow factory workshop: {PK} partly disassembled with its hood and fenders removed and laid out on the floor, engineers in white coats measuring a fender with large calipers a few meters from the car",
'c12':"close view of an engineer's hands measuring a car bolt with steel calipers on a workbench, a notebook beside with no readable text, lamp light",
'c13':"a big straight-eight car engine on an engine stand being taken apart, parts laid out in rows on a cloth, 1940s workshop",
'c14':"drafting tables with large paper tracings of car body curves, lamps, rulers, French curves, 1944, the drawings only lines with no text",
# P19
'c15':"a long 1940s brick car factory in Detroit with many windows and smokestacks, autumn, 1940s cars parked on the street, no signs",
'c16':"huge steel stamping dies and a giant metal press in a 1940s press shop, workers in caps standing beside, sparks, haze",
'c17':"Soviet toolmakers in a 1945 machine shop cutting a big steel die block with a milling machine, sparks, lamps",
# P20
'c18':f"five identical black 1945 ZIS-110 limousines (copies of a 1942 Packard: very long hoods, tall narrow chrome grilles, headlights in flowing fenders){PARK}, lined up side by side in a factory yard, seen from the front, August 1945",
'c19':f"{ZS} seen from the front driving toward the viewer on a wide Moscow boulevard in 1946{DRV}, trees, old buildings",
'c20':f"{ZS} seen from behind driving away along a wide Moscow boulevard, autumn trees, 1947",
# P21
'c21':f"a heavy armored black 1947 limousine (like a 1942 Packard with thick glass windows){PARK}, seen from the front in a dark garage, two guards in greatcoats standing far away by the wall",
'c22':f"four identical long black 1940s limousines{PARK}, seen from the front in a row in a dark palace courtyard at night, lamp light",
'c23':f"close low view of the tall chrome grille of {ZS}{PARK}, snow on the hood, winter",
# P22
'd01':f"{PO} seen from the front at the end of a factory assembly line in 1946, empty, workers standing aside, overhead lights",
'd02':f"a Soviet family of three in 1940s clothes looking down from an apartment window at {PO}{PARK} in the snowy courtyard below",
'd03':"a long line of people in 1950s coats waiting in a corridor outside an office door, wooden benches, grey light",
# P23
'd04':f"{MO} seen from the front driving toward the viewer on a 1947 Moscow street{DRV}, old buildings",
'd05':"a long freight train carrying crated factory machines on flatcars across a snowy plain in 1946, steam locomotive",
'd06':"a Soviet car designer in a 1950s shirt and tie sketching the outline of a long car on a big drawing board, lamp, the sketch only lines with no text",
# P24
'd07':"a sunny 1950s Detroit boulevard with big chrome American cars with tailfins seen from the front, pedestrians, bright colors",
'd08':f"{VO}{PARK}, seen from the front on a 1956 Moscow street, old buildings, summer",
'd09':"close view of a 1950s car dashboard with a chrome radio and round gauges, steering wheel, no readable text, warm light",
'd10':f"{VO} seen from behind driving away on a country road with birch trees, summer, dust",
# P25
'd11':f"{CK}{PARK}, seen from the front on a wide empty square with old government buildings, 1959, winter",
'd12':f"{P55}{PARK}, seen from the front on an American suburban street in 1955, trees, houses",
'd13':"a big 1950s chrome V8 engine on an engine stand in a clean workshop, valve covers, air cleaner, lamp light",
'd14':f"three {CK}s seen from behind driving in a line along a wide boulevard, police motorcycles far ahead, 1960s",
# P26
'd15':"an abandoned 1940s car factory in Detroit in 1959, broken windows, empty weedy parking lot, grey sky",
'd16':f"{CK}{PARK}, seen from the front at dusk on a snowy Moscow street, street lamps, falling snow",
'd17':f"an old rusting 1950s American luxury sedan{PARK}, seen from the front in a field of tall grass, sunset",
# P27
'd18':"an elderly American industrialist in a dark suit and hat seen from behind looking at a factory at sunset from a hill, smokestacks",
'd19':"an empty dark wood office at night with a big desk, a green lamp, an old black telephone, heavy curtains, 1944",
'd20':f"{MA} seen from behind driving away on a lonely road at sunset, long shadows",
# P28
'd21':f"a museum hall with three old 1930s and 1940s black cars{PARK}, seen from the front in a row, soft light",
'd22':"close view of a 1940s chrome car grille with vertical bars and a round headlight, reflections, dramatic light",
'd23':"a long empty road splitting in two directions across a wide plain at dusk, one side green American farmland with a red barn, the other side snowy birch forest",
'd24':f"{ZS}{PARK}, seen from the front on a quiet foggy street at dawn, old buildings",
# P29
'd25':f"{ZS} seen from behind driving away on a long empty road toward a sunset, cinematic",
'd26':"the wide Volga river at sunset, a big old factory with smokestacks silhouetted on the far bank, a river barge, golden light",
}
I=lambda n:('img',n)
S=lambda n,l,s='':('stat',n,l,s)
T=lambda t,s='':('title',t,s)
M=lambda m:('map',m)
P={
0:[I('z01'),I('z02'),I('z03'),T("STALIN'S COPY",'HOW DETROIT BUILT THE SOVIET CAR'),I('z04')],
1:[T('PART I','THE DEAL'),I('a01'),S('20,000,000+','CARS AND TRUCKS IN AMERICA','1928'),I('a02'),S('20,000','CARS IN THE SOVIET UNION','1928 · ROUGHLY')],
2:[I('a03'),I('a04'),I('a05'),I('a06')],
3:[M('deal'),I('a07'),I('a08'),S('72,000','FORD CARS AND TRUCKS IN KITS','THE 1929 AGREEMENT'),I('a09')],
4:[I('a10'),I('a11'),I('a12'),I('a13')],
5:[I('a14'),I('a15'),I('a16'),I('a17')],
6:[M('volga'),I('a18'),I('a19'),I('a20'),I('a21')],
7:[I('a22'),I('a23'),T('JANUARY 1, 1932','THE PLANT ON THE VOLGA OPENS'),I('a24')],
8:[T('PART II','THE FORD ON THE VOLGA'),I('b01'),I('b02'),S('41,917','GAZ-A CARS BUILT','1932–1936'),I('b03')],
9:[I('b04'),I('b05'),I('b06'),I('b07')],
10:[I('b08'),I('b09'),I('b10'),I('b11')],
11:[I('b12'),S('1,000,000','GAZ-AA TRUCKS BY 1938','NEARLY ONE MILLION "POLUTORKAS"'),I('b13'),I('b14')],
12:[I('b15'),I('b16'),S('62,888','GAZ-M1 "EMKA" SEDANS BUILT','BASED ON THE 1934 FORD MODEL 40'),I('b17'),I('b18')],
13:[I('b19'),I('b20'),I('b21'),I('b22')],
14:[I('b23'),I('b24'),I('b25'),I('b26')],
15:[T('PART III','WAR AND THE PACKARD'),M('barbarossa'),I('c01'),I('c02')],
16:[I('c03'),T('THE ROAD OF LIFE','LAKE LADOGA · WINTER 1941–42'),I('c04'),I('c05'),I('c06')],
17:[I('c07'),I('c08'),I('c09'),I('c10')],
18:[I('c11'),I('c12'),I('c13'),I('c14')],
19:[I('c15'),I('c16'),I('c17')],
20:[I('c18'),S('140 HP','SIX-LITER STRAIGHT-EIGHT','ZIS-110 · 1945'),I('c19'),S('73','SOVIET FACTORIES SUPPLIED PARTS'),I('c20')],
21:[I('c21'),S('7+ TONS','THE ARMORED ZIS-115'),I('c22'),S('2,089','ZIS-110 LIMOUSINES BUILT','1946–1958'),I('c23')],
22:[T('PART IV','THE COPY NEVER STOPPED'),I('d01'),S('16,000','RUBLES FOR A NEW POBEDA','AVERAGE WAGE: ABOUT 600 A MONTH'),I('d02'),I('d03')],
23:[I('d04'),I('d05'),I('d06')],
24:[I('d07'),I('d08'),I('d09'),I('d10')],
25:[I('d11'),I('d12'),S('3,179','GAZ-13 CHAIKAS BUILT','1959–1981 · FOR THE ELITE ONLY'),I('d13'),I('d14')],
26:[I('d15'),S('1958','THE LAST REAL PACKARD'),I('d17'),I('d16')],
27:[I('d18'),I('d19'),I('d20')],
28:[I('d21'),I('d22'),I('d23'),I('d24')],
29:[I('d25'),I('d26'),('end',)],
}
used=[x[1] for v in P.values() for x in v if x[0]=='img']
assert len(used)==len(set(used)) and set(used)==set(IMG), (set(IMG)^set(used))
