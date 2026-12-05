import json
exec(open('shots.py').read())
R2={
'z05':"a cardboard shoebox full of old folded paper letters sitting alone on wooden attic floorboards, dust in a sunbeam from a small window, empty attic, nobody in the room, no people"+IN+NV,
'a01':f"{ED} in a sweater standing in a small 1940s kitchen next to his mother in an apron, wooden cupboards behind, warm lamp light, no radio, no television"+IN+NV,
'b04':"a straw bayonet training dummy hanging from a wooden post on an empty dusty training field in Georgia, tall pine trees, tiny soldiers far away in the distance"+NV,
'b05':"a recruit sitting on his bunk at night cleaning a single long wooden-stocked 1940s rifle with a cloth, the rifle lying flat across his lap, seen from the side, dim lamp, other bunks behind"+IN+ONE+NV,
'b09':f"{ED} standing at a wooden counter of a 1940s army canteen holding a chocolate bar, shelves behind with plain unlabeled boxes and glass jars, no writing anywhere"+IN+NV,
'b10':"a long dark army barracks at night, two rows of metal bunks with soldiers lying asleep under grey wool blankets, moonlight through the windows, everyone asleep"+IN+NV,
'c03':"a huge grey ocean liner with three grey funnels sailing alone on a stormy grey Atlantic ocean seen from far away, plain grey hull with no markings, white wake, the only ship on the whole ocean",
'c08':"an army censor officer in uniform sitting alone at a desk reading a letter under a green lamp, piles of envelopes on the desk, only one person in the room"+IN+NV,
'c13':"a 1940s twin-engine propeller cargo plane seen from far away flying above white clouds at sunset, plain olive plane with no markings, only clouds and sky below",
'c31':"a dark green hedgerow seen from far away across a grassy field, small puffs of grey smoke and tiny muzzle flashes coming from inside the hedge, nobody visible"+NV,
'c33':"a few small plain brown waxed cardboard boxes, small unlabeled metal tins and square crackers lying on a muddy log in a forest, nobody, plain packaging with no printing and no writing"+NV,
'c38':"a row of cots inside a canvas army field hospital tent, wounded soldiers lying under grey blankets, one army nurse walking between them, lantern light"+IN+NV,
'c41':"an empty cozy 1940s living room at Christmas, a small decorated tree, a cake on a table, an empty armchair, snow falling outside the window, nobody in the room, no people"+IN+NV,
'd02':"a dark snowy pine forest horizon before dawn seen from very far away, the sky lit by many orange flashes of distant artillery fire, nobody visible"+NV,
'd17':f"{ED} bareheaded, holding his one steel helmet in both hands, standing alone in front of a tall barbed wire fence and a wooden watchtower on a grey day, shocked face"+ONE+NV,
'd20':f"{ED}, bareheaded with short light brown hair and no helmet, sitting in the middle of an empty sunny country road, eyes closed, smiling, exhausted, green fields"+ONE+NV,
'd30':"a mother in a long 1940s winter coat and hat running with open arms along a snowy train station platform, steam clouds behind her, seen from the front, no signs",
'd31':f"an older woman about fifty years old with grey hair in a winter coat hugging her son {ED} in an army overcoat on a snowy station platform, mother and son, she is much older and shorter than him"+NV,
'd38':"rows of white marble crosses on green grass in a quiet military cemetery in Europe under a soft evening sky, trees, empty cemetery, no people"+NV,
}
L=[];k=0
for n,p in R2.items():
    for c in range(4): L.append({"name":f"{n}_{c+3}","prompt":STY+p+"."+END,"seed":9101+k*4+c})
    k+=1
json.dump(L,open('prompts_r2.json','w'),indent=0);json.dump(R2,open('r2_scenes.json','w'),indent=0);print(len(L))
