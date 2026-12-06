import json
exec(open('r2.py').read().split("if __name__")[0])
NB=", nobody, no people"
R4={
'a05':"the wide Volga river at sunset, calm water, forested far bank, golden light, seen from a high bank"+NB+NV,
'a09':"a can of dark grey paint and a wide brush on a wooden factory bench, a few bare dull metal trim strips lying beside it, warm lamp light"+IN+NB+NV,
'a12':"one welder in a dark welding mask and leather apron welding a huge steel plate in a dark 1943 factory, a shower of bright sparks"+IN+ONE+NV,
'a13':"tall stacks of new black truck tires and steel army wheels in a huge 1943 factory warehouse, overhead lights"+IN+NB+NV,
'a15':IMG['a15'],
'a21':"a steam locomotive pulling a long freight train of closed boxcars over a steel bridge at dusk, seen from far away, smoke",
'b03':"an empty country road at dusk with one old gasoline pump standing alone beside a closed wooden shack, seen from far away"+NB+NV,
'b05':"pliers, a coil of wire, a wrench and an oily rag on an old wooden garage workbench, warm evening light"+IN+NB+NV,
'b13':"a crowd of 1940s men, women and children seen from behind at night, looking through a big glowing shop window, warm light on their faces and hats"+NV,
'b14':"strings of glowing light bulbs hanging over an empty gravel lot at night, a small wooden office shack"+NB+NV,
'c01':"factory workers in caps and overalls clapping and cheering inside a big sunlit factory hall in summer 1945"+IN+NV,
'c06':"tall stacks of new rubber car tires in a factory warehouse, sunlight through high windows"+IN+NB+NV,
'd02':"pencil sketches of long low smooth cars drawn only in lines on a drafting table, a ruler, an eraser and pencils, lamp light"+IN+NB+NV,
'd04':"a quiet tree-lined small town street in Indiana at dusk, brick houses with lit windows, empty road"+NB+NV,
'd06':"a winding empty country highway through green fields in summer, seen from a hill, telephone poles, white clouds"+NB+NV,
'd10':"an enormous empty factory hall with a long empty assembly conveyor and rows of hanging lamps, a few tiny workers far away"+IN+NV,
'd11':"bright spotlights shining on an empty dark stage in a 1947 exhibition hall, a small crowd seen from behind waiting in the dark"+IN+NV,
'd13':"snow falling on the brick buildings and tall chimneys of a Soviet factory yard, workers in fur hats walking far away"+NV,
'd18':"a group of four Soviet officials in long dark coats and fur hats standing in the snow talking, factory buildings behind, winter"+NV,
'd20':"a happy young couple in 1940s clothes walking out through glass doors onto a sunny sidewalk, smiling, holding hands"+NV,
'e02':"close view of frost-covered steel hooks hanging from a still overhead conveyor chain in a cold empty factory, blue light"+IN+NB+NV,
'e08':"a long empty desert highway at noon, heat haze, mesas in the distance, telephone poles"+NB+NV,
'e10':"a single glowing streetlamp over an empty wet brick street at dusk, reflections in puddles"+NB+NV,
'e11':"a classic car show seen from far away on a green lawn under big trees, rows of tiny old cars and small visitors, sunny",
'e14':"a 1970s gas station at night seen from far away, glowing canopy lights over one empty pump island, dark road"+NB+NV,
'e15':"a wooden workshop wall with hanging hand tools and one old chrome car bumper leaning against it, warm light"+IN+NB+NV,
'z01':"a young American man in a 1946 double-breasted suit and fedora seen from behind walking toward the big glowing glass doors of a building at night"+ONE+NV,
}
L=[{"name":n,"prompt":STY+p+"."+END2,"seed":12001+k*19} for k,(n,p) in enumerate(R4.items())]
json.dump(L,open('prompts_r4.json','w'),indent=0);json.dump(R4,open('r4_scenes.json','w'),indent=0);print(len(L))
