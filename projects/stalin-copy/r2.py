import json
exec(open('shots.py').read())
STY2=STY.replace("historically accurate period vehicles, clothes and buildings","historically accurate 1930s to 1950s clothes and buildings")
NV=", no cars, no trucks, no vehicles, no trains"
CK2="a long black 1959 Soviet GAZ-13 Chaika limousine (late-1950s American-style luxury car: long low body, wraparound panoramic windshield, wide chrome grille with fine vertical bars, twin headlights under chrome hoods, small pointed rear tailfins, chrome side spear trim, black paint, no badges and no lettering)"
FAR=", seen far away and small in the distance"
N={
'a05':"a single Russian factory manager in a 1920s cap sitting alone at a wooden desk inside a small dim room at night, reading a thick book with a blank cover under a green desk lamp, bookshelves behind, indoors, only one person"+NV,
'a14':"wooden crates lashed with ropes on the open deck of a cargo ship far out on a stormy grey ocean in 1930, big waves, no land in sight, two sailors in oilskins holding a rope"+NV,
'a15':"a long 1930 factory assembly hall seen from high above, many identical small black boxy 1930 cars standing in two straight neat rows with wide gaps between each car, every car empty, small workers in the aisle between the rows, overhead lamps, no signs",
'a17':f"one {MA[2:]}{PARK}, seen from the front, alone on a snowy 1930 Moscow street, old buildings with onion domes far away, no other vehicles",
'a19':"hundreds of peasant workers in padded coats digging a huge pit by hand with shovels and wooden wheelbarrows on a snowy field, winter 1930, wooden scaffolding, steam breath, no machines"+NV,
'a20':"an architect in a white shirt and vest alone in a dark office at night drawing on a big drafting table under a desk lamp, rolled paper drawings, the drawing only thin lines, a window with a dark night sky, indoors, only one person"+NV,
'a21':"a gigantic factory building under construction on a flat steppe in 1930, huge steel skeleton frames and saw-tooth roof trusses, tall wooden cranes, tiny workers climbing, dust"+NV,
'b02':"close view of a single 1930s four-cylinder car engine block resting on a wooden workbench in a workshop, spark plug wires, carburetor, wrenches on the bench, warm lamp light, no wheels, no fire"+NV,
'b05':"a civilian American toolmaker in a flat cap and work apron teaching two young civilian Soviet factory workers in work shirts beside a big metal-turning lathe machine in a 1933 factory, metal shavings, lamps, nobody in uniform"+NV,
'b06':"two young American brothers in their twenties in civilian 1930s work shirts and flat caps standing side by side indoors in a big factory machine hall with lathes and drive belts, confident smiles"+NV,
'b08':"factory workers in padded coats and fur hats walking on foot along a snowy path through a heavy blizzard at dawn toward distant factory smokestacks, deep snow"+NV,
'b11':"one frustrated Soviet foreman in a cap holding a broken metal gear in his hands, standing in a factory, a single worker repairing a machine far behind him, no text"+NV,
'b14':"two small 1930s dark green trucks seen far away on a dirt road crossing wide golden wheat fields at harvest, tiny in the distance with a dust trail, evening, peasant women with sheaves in the foreground",
'b18':f"{EM}{FAR}, driving on a muddy country road between birch trees, autumn, no other vehicles",
'b22':"close-up of the tall pointed chrome radiator grille with vertical bars and one round headlight of a black 1942 Packard limousine filling the frame, rain drops, night reflections, no badges, no lettering",
'b24':f"{PK}{FAR}, on a snowy Moscow street at night, old buildings, street lamps, falling snow, no other vehicles",
'c01':"a long column of small 1930s dark green trucks seen from far away on a dusty road through fields in summer 1941, tiny in the distance, Soviet soldiers marching beside the road, smoke on the horizon",
'c02':"the burned-out blackened wreck of a single 1930s truck lying in a scorched field, smoke rising, ash, grey sky, no other vehicles",
'c03':"an enormous flat frozen lake at night under stars, snow blowing across the ice, far away on the horizon a thin line of tiny dim headlights of small trucks crossing, no buildings, no town",
'c07':"a big factory complex burning at night seen from very far away across a dark empty field, orange fires and explosions, searchlight beams crossing the sky, smoke clouds, no signs"+NV,
'c12':"close view of a pair of hands using steel calipers to measure a large bolt on a workbench indoors, lamp light, metal parts, no text, no writing"+NV,
'c14':"an empty drafting room at night with several drafting tables covered in large paper sheets of curved car body lines, lamps, rulers, French curves, indoors, no people, no text"+NV,
'c17':"Soviet toolmakers in work clothes operating a big milling machine cutting a steel block in a 1945 machine shop, sparks, warm lamps, indoors, no text"+NV,
'c20':f"{ZS}{FAR}, driving along a wide autumn Moscow boulevard with trees, 1947, no other vehicles",
'c22':"three long black 1940s limousines (like a 1942 Packard) parked side by side with wide gaps between them in a dark palace courtyard at night, front view, each car separate and complete, all empty, lamp light",
'd07':"a sunny 1950s American main street, one long pink and white 1957 American sedan with tall chrome tailfins parked at the curb, empty, seen from the rear corner showing its tailfins and round taillights, pedestrians on the sidewalk, no signs, no lettering",
'd09':"close view of the dashboard of a 1956 car: a single steering wheel on the left, a chrome radio with two round knobs in the center, round analog gauges, no text, warm light",
'd10':f"{VO}{FAR}, driving on a country road between birch trees, summer, dust, no other vehicles",
'd11':f"{CK2}{PARK}, seen from the front on a wide snowy square with old government buildings, 1959",
'd12':f"{P55.replace('no badges and no lettering','plain chrome with no emblem, no script, no badges and no lettering')}{PARK}, seen from the front on an American suburban street in 1955, trees, houses, no other vehicles",
'd14':"three long black late-1950s limousines with small tailfins driving in a line along a wide empty boulevard, seen far away and small in the distance, two motorcycles ahead, 1960s",
'd16':f"{CK2}{PARK}, seen from the front at dusk on a snowy Moscow street, street lamps, falling snow",
'd17':"an old rusting 1950s American sedan with a plain body, no emblem and no lettering, parked and empty, seen from the front in a field of tall grass at sunset",
'd23':"a lonely dirt road across a wide plain at dusk that forks into two directions, on the left green farmland with a red barn, on the right a snowy birch forest"+NV+", no people",
'd25':f"{ZS}{FAR}, on a long empty straight road heading toward a huge sunset, no other vehicles",
}
L=[];k=0
for n,p in N.items():
    for c in range(3): L.append({"name":f"{n}_{c}","prompt":STY2+p+"."+END,"seed":9101+k*3+c})
    k+=1
json.dump(L,open('prompts_r2.json','w'),indent=0);json.dump(N,open('r2_scenes.json','w'),indent=0);print(len(L))
