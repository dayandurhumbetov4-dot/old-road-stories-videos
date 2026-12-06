import json
exec(open('r2.py').read().split("if __name__")[0])
RS="small rounded 1940s American sedan with a smooth bare painted hood, separate round fenders and two round headlights"
NB=", nobody, no people"
R3={
'a01':"a sunny 1946 American main street seen from far away, people in hats walking on the sidewalks, a few small rounded 1940s cars parked far away along the curb, plain brick buildings with no signs",
'a03':"an enormous long low plain brick tank factory with big open doors, smoke from chimneys, one single small olive drab tank waiting far away in the empty yard, seen from far away, grey sky",
'a05':"a huge old car factory with smokestacks on the far bank of a wide river at sunset, one empty river barge, golden light, seen from far away"+NB+NV,
'a09':f"one dark {RS}, parked alone at night under a single streetlamp in falling snow, seen from medium distance, its grille painted dull dark grey with no chrome shine anywhere, empty with nobody inside, no license plate",
'a12':"a long row of olive drab tank hulls without turrets standing on a factory floor, about four meters between each hull, workers on platforms, welding sparks, overhead cranes"+IN,
'a13':"one small open-top olive drab 1940s Willys army jeep (no roof, no doors, flat hood with only a white star, round headlights, vertical slotted grille) parked empty on a dirt road, seen from the front at medium distance, nobody inside, dust",
'a14':"a huge 1943 factory hall with long rows of big silver aircraft wings resting on wooden assembly stands, scaffolding, tiny workers, bright lights, seen from far away"+IN+NV,
'a15':IMG['a15'],
'a19':f"a row of dark rounded 1940s sedans parked in deep snow at night, seen from far away, no chrome shine, empty with nobody inside",
'a21':"a long freight train of closed brown boxcars pulled by a steam locomotive crossing a snowy plain, seen from far away, smoke, winter",
'b03':"an old 1940s gas station at dusk seen from medium distance, two old gasoline pumps with blank white round glass globes on top, a small plain building with lit windows"+NB+NV,
'b04':"an old rusty black 1930 Ford Model A sedan parked beside a weathered wooden barn on a 1945 farm, seen from far away, chickens, dry grass, nobody",
'b05':"one man in rolled shirt sleeves inside a dim small garage leaning over the open engine bay of an old 1930s car, only the front of the car with the hood open visible, tools on a bench, warm light"+IN+ONE,
'b13':f"a crowd of people seen from behind at night standing at the big glass window of a car showroom, inside the bright showroom one {RS} parked far away, soft glowing lights",
'b14':f"a 1946 used car lot at night seen from far away, several {RS}s parked in a row with space between them, strings of light bulbs above"+NB,
'b15':"a proud young family, father in a suit, mother in a 1940s dress and a little boy, standing on the lawn in front of a small white house, sunny afternoon"+NV,
'b16':"a long freight train of closed brown boxcars pulling away from a huge car factory, seen from far away, summer 1946, smoke",
'c01':f"one white {RS}, rolling slowly out of huge open factory doors, seen from far away, workers standing on both sides clapping, summer light",
'c04':f"one {RS}, parked on a quiet street at dusk, seen from medium distance, its round headlights glowing, trees, empty with nobody inside",
'c06':"aerial view of a factory lot filled with neat rows of new rounded 1940s cars, seen from high above and far away, summer 1946"+NB,
'c07':"rows of unpainted grey bare metal car body shells hanging from an overhead chain conveyor in a 1946 factory, no wheels, no glass, no doors, workers below"+IN,
'c13':"a 1946 car plant where workers in overalls stand idle with arms crossed beside a stopped empty conveyor, dim light, no cars"+IN+NV,
'c21':"an empty 1940s car design studio at dawn, large car sketches made only of pencil lines pinned to the wall, empty drafting tables, sunlight through tall windows"+IN+NB+NV,
'd02':"a small smooth featureless clay scale model of a long low car on a wooden table in a design studio, two designers in white shirts standing beside it looking at it, plain wall, lamp light"+IN,
'd03':f"a grand 1940s hotel ballroom with chandeliers seen from far away, an elegant crowd in suits and dresses standing in a circle around one long low smooth two-tone car on a low stage under spotlights",
'd04':f"{ST}{PARK}, seen from medium distance on a quiet tree-lined street at dusk, warm light",
'd05':f"a group of 1946 townspeople in hats on a sidewalk laughing and pointing at a long low smooth two-tone cream and green car parked across the street, seen from far away",
'd06':f"a long low smooth two-tone cream and green 1947 car driving on a winding country highway, seen from far away from a hill, green fields, summer",
'd09':f"a smooth slab-sided maroon 1947 sedan with no separate fenders parked in front of a huge low plain factory building, seen from far away"+NB,
'd10':"a gigantic factory hall with a long assembly line of smooth maroon sedans seen from far away and high above, tiny workers, overhead lights"+IN,
'd11':"a low wide streamlined maroon 1948 sedan parked in a dark hall at night, seen from the front at medium distance, three glowing round headlights in a row across its front with the third headlight exactly in the center of the nose, smooth bare hood, empty with nobody inside",
'd13':f"a smooth rounded dark green 1946 Pobeda fastback sedan parked in the snowy yard of a Soviet factory, seen from far away, workers in fur hats standing nearby, brick buildings",
'd18':f"a group of Soviet officials in long coats and fur hats standing in the snow, a smooth rounded dark green fastback sedan parked far behind them, factory buildings, winter"+", nobody inside the car",
'd20':"a 1946 American car salesman in a striped suit shaking hands with a happy young man and his wife in a bright showroom, polished floor, big windows, plain walls"+IN+NV,
'e01':"a wooden desk under a green lamp at night, five black and white photographs of rounded old cars laid in a row, one magnifying glass, a coffee cup"+IN+NB,
'e02':"an empty frozen car assembly line covered with frost, hooks hanging still, cold blue light through high windows, plain bare walls"+IN+NB+NV,
'e03':"a twin-boom 1940s P-38 Lightning fighter plane flying over white clouds, seen from below and from the side: two engines on the wing each continuing back into a long thin boom, the two booms joined at the tail, a small cockpit pod in the middle, unpainted silver, no markings",
'e04':"a 1940s car designer in a white shirt sitting alone at a drafting table drawing a long car with small tail fins in pencil lines, desk lamp, plain bare wall"+IN+ONE+NV,
'e06':"the facade of a grand Art Deco hotel in New York City at night, warm lit windows, plain stone facade, crowds on the sidewalk, seen from far away, no signs anywhere"+NV,
'e07':f"a grand hotel hall seen from far away, a crowd in suits standing around a stage where one low smooth pale green 1949 sedan with flat sides is parked under spotlights",
'e08':f"one low smooth pale green 1949 sedan with flat sides driving on a long empty desert highway, seen from far away from a hill, telephone poles, sunny",
'e10':f"an old rounded dark 1946 sedan with separate fenders and a low smooth pale green 1949 sedan with flat sides parked a few meters apart on an empty street at dusk, seen from far away, glowing streetlamp"+NB,
'e11':f"one {RS} parked alone on green grass at a sunny classic car show, seen from far away, a few visitors standing nearby, trees"+", nobody inside",
'e14':"a long line of big boxy early-1970s American sedans waiting at a gas station at night, seen from far away, glowing gas station canopy lights, every car separate"+NB,
'e15':"a row of five old chrome car grilles of different 1940s designs leaning against a wooden workshop wall, warm light"+IN+NB+NV,
'e17':"aerial view of a new 1949 four-lane highway winding through green hills with small cars on it, seen from high above, no pedestrians",
'z01':"a young American man in a 1946 double-breasted suit and fedora walking through the open glass doors of a bright car showroom, seen from behind, plain walls"+IN+NV,
'z02':f"one {RS}, parked alone in the middle of a bright 1940s car showroom under warm lights, seen from medium distance, polished checkered floor, big windows, empty with nobody inside",
'z05':f"two {RS}s, one dark blue and one maroon, parked side by side a few meters apart under a streetlamp at dusk, seen from far away, not touching"+NB,
}
CARS={'a09','a19','b13','b14','c01','c04','d03','d04','d05','d06','d09','d11','d13','d18','e07','e08','e10','e11','z02','z05','e14','e03','a13','a03','a12'}
L=[];k=0
for n,p in R3.items():
    for c in (['a','b'] if n in CARS else ['a']):
        L.append({"name":f"{n}_{c}","prompt":STY+p+"."+END2,"seed":9901+k*17});k+=1
json.dump(L,open('prompts_r3.json','w'),indent=0);json.dump(R3,open('r3_scenes.json','w'),indent=0);print(len(R3),len(L))
