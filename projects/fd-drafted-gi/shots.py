STY=("Single full-bleed hand-painted graphic novel illustration (one image, not a comic page, no panels, no border, no frame, no margin), "
 "full color, muted sepia, olive, rust and cream WW2 palette, bold ink outlines, subtle halftone texture, cinematic lighting, wide 16:9 composition "
 "filling the whole image edge to edge, strong foreground and distant background for depth, historically accurate 1940s clothes, uniforms and buildings, "
 "no text, no letters, no numbers, no signs, no banners, no flags, no logos, no badges. Scene: ")
END=" Anatomically correct people with one head, two arms and two legs each, every face natural, clearly separate from objects and from each other."
ED="a skinny eighteen-year-old American soldier named Eddie (thin clean-shaven boyish face, short light brown hair, freckles, slightly big ears)"
EDH=ED+" wearing a round 1940s US M1 steel helmet and an olive drab wool field jacket"
SAL="a stocky dark-haired American soldier in his twenties with stubble and a big nose, round M1 steel helmet, olive drab field jacket"
NV=", no cars, no trucks, no vehicles, no trains"
IN=", indoors"
ONE=", only one person"
PAPER="a sheet of thin letter paper covered with tiny faint illegible pencil scribbles"
IMG={
# P0 hook
'z01':f"{ED} with a freshly shaved head lying awake on a steel army bunk in a long dark wooden barracks at night, rows of bunks with sleeping soldiers behind him, moonlight through windows{IN}{NV}",
'z02':f"close view of {ED} in a white undershirt wincing as an army medic in a white coat gives him a shot in the upper arm, a line of young men waiting behind{IN}{NV}",
'z03':f"a small brick 1940s Ohio high school building on a winter morning, bare trees, students in coats walking in{NV}",
'z04':f"a tough American drill sergeant in a campaign hat and khaki shirt shouting at a line of young recruits standing at attention on a dusty Georgia parade ground at dawn, wooden barracks behind{NV}",
'z05':f"a cardboard shoebox full of old folded letters and envelopes on a dusty attic floor, warm light from a small attic window{IN}{NV}",
# P1
'a01':f"{ED} in a 1940s sweater and cap standing with his mother in a small kitchen of a modest Ohio house, a radio on the shelf, warm lamp light{IN}{NV}",
'a02':f"a 1940s American family listening to a big wooden radio in a living room at night, worried faces, father in shirt sleeves, mother with apron{IN}{NV}",
'a03':f"a crowded high school classroom in 1942, teenage boys in sweaters at wooden desks turning to look at the window, autumn light{IN}{NV}",
'a04':f"a long line of young American men in civilian 1940s coats and hats waiting outside a brick government building in winter, breath steaming{NV}",
'a05':f"hundreds of American soldiers in olive drab uniforms marching in a long column on a dirt road between pine trees, seen from the front, dust in the air{NV}",
# P2
'a06':f"an elderly mailman in a 1940s uniform and cap walking up the steps of a small wooden house porch in snow holding an envelope{NV}",
'a07':f"a 1940s army medical examination hall, young men in white underwear standing in a row while doctors in white coats check them with stethoscopes{IN}{NV}",
'a08':f"an army doctor in a white coat looking into the mouth of a nervous young man in a white undershirt, medical cabinet behind{IN}{NV}",
'a09':f"a disappointed young man in a 1940s coat and hat walking out of a brick building down the steps alone on a grey winter day{ONE}{NV}",
# P3
'a10':f"{ED} in a new olive drab uniform that is too big for him, sitting on a footlocker in a wooden barracks writing a letter with a pencil on his knee{IN}{NV}",
'a11':f"army supply clerks handing piles of folded olive uniforms and brown leather boots across a wooden counter to a line of recruits{IN}{NV}",
'a12':f"a mother in a 1940s house dress reading a letter by the kitchen window of a small Ohio house, afternoon light{IN}{ONE}{NV}",
# P4 Camp Wheeler
'b01':f"a wide view of a 1940s army training camp in Georgia, rows of long wooden barracks, red clay ground, tall pine trees, soldiers drilling in the distance{NV}",
'b02':f"soldiers in olive uniforms and M1 helmets crawling on their bellies in red mud under barbed wire on a training field, smoke drifting{NV}",
'b03':f"{EDH} lying prone aiming an M1 Garand rifle on a dusty rifle range, other recruits lying in a row far to the side, targets far away{NV}",
'b04':f"a row of recruits in olive uniforms practicing bayonet thrusts at straw dummies on a training field, a sergeant watching{NV}",
'b05':f"close view of hands taking apart an M1 Garand rifle on a green army blanket, rifle parts laid out neatly, lamp light{IN}{NV}",
'b06':f"recruits in olive uniforms with heavy packs running in a column on a red dirt road through pine woods at dawn, seen from the front{NV}",
'b07':f"{EDH} exhausted, sitting on the ground against a pine tree after a long march, canteen in hand, sweat on his face{ONE}{NV}",
# P5 pay
'b08':f"a paymaster officer at a wooden table counting dollar bills into the hand of {ED}, other soldiers waiting in line{IN}{NV}",
'b09':f"{ED} at a 1940s army post exchange counter buying candy bars and a pack of cigarettes, shelves of goods behind{IN}{NV}",
'b10':f"a long army barracks at night, two rows of bunks with dozens of sleeping soldiers, one soldier sitting awake on his bunk looking at a small photograph{IN}{NV}",
'b11':f"{ED} sitting alone on the wooden steps of a barracks at dusk looking at a small photograph of his family, pine trees behind{ONE}{NV}",
# P6 letter two
'b12':f"{EDH} standing proudly on a rifle range holding an M1 Garand rifle, a sergeant nodding beside him, targets in the distance{NV}",
'b13':f"a group of young soldiers in olive uniforms sitting on footlockers in a barracks listening to a sergeant who points at a wall map{IN}{NV}",
'b14':f"{ED} sitting on his bunk writing a letter, looking up thoughtfully, warm lamp light{IN}{ONE}{NV}",
# P7 Queen Mary
'c01':f"a crowded 1940s railway station platform at night with steam, soldiers in olive uniforms with duffel bags waiting, a steam locomotive far in the background",
'c02':f"the huge grey-painted ocean liner RMS Queen Mary (three tall funnels painted grey) docked at a New York pier at dusk, long lines of tiny soldiers walking up the gangways",
'c03':f"the grey troopship Queen Mary with three grey funnels sailing fast alone across a stormy grey Atlantic ocean, big white wake, seen from far away, no other ships",
'c04':f"the crowded interior of a former luxury liner cabin turned into troop quarters, soldiers sleeping in tall stacks of canvas bunks, elegant wood paneling behind{IN}{NV}",
'c05':f"soldiers in olive uniforms and life vests crowded at the rail of a ship deck, staring at the grey ocean, wind and spray{NV}",
'c06':f"a long line of soldiers holding mess tins waiting in a crowded ship galley corridor, steam from big cooking pots{IN}{NV}",
# P8 England
'c07':f"a wet English village street in the rain in 1943, small stone cottages, American soldiers in raincoats walking past a red telephone box{NV}",
'c08':f"an army censor officer at a desk with a lamp reading a soldier's letter with a pen in hand, piles of envelopes{IN}{ONE}{NV}",
'c09':f"rows of round tents and Nissen huts of an American army camp in the green English countryside under grey rain clouds, soldiers walking between them{NV}",
'c10':f"{EDH} in a raincoat standing in the rain in a muddy English field, other soldiers training in the background{NV}",
# P9 V-mail
'c11':f"{ED} at a table writing on a small special letter sheet with a pencil, candle and helmet beside him{IN}{ONE}{NV}",
'c12':f"a 1940s army office with a big boxy microfilm camera on a stand, a woman clerk in uniform feeding letter sheets into it{IN}{NV}",
'c13':f"a twin-engine 1940s cargo plane flying above the clouds over the ocean at sunset, seen from the side, no markings",
'c14':f"thirty-seven bulging canvas mail sacks piled high in a warehouse next to one single small mail sack on the floor, dramatic light{IN}{NV}",
'c15':f"a mother in a 1940s dress sitting at a kitchen table holding a small photographic letter with a magnifying glass, lamp light{IN}{ONE}{NV}",
# P10 replacement
'c16':f"a grey English Channel at dawn in summer 1944, many landing ships far away near a beach with balloons above, gulls{NV}",
'c17':f"a muddy tent city replacement depot in France, rows of tents, bored soldiers with duffel bags sitting and waiting{NV}",
'c18':f"one olive drab 1940s US Army deuce-and-a-half truck with a canvas-covered cargo bed parked far away at the edge of a field at night, empty with nobody inside, soldiers with duffel bags walking toward it in moonlight",
'c19':f"{EDH} standing alone at night in a dark French orchard holding his rifle and a duffel bag, tired veteran soldiers sitting under trees ignoring him{NV}",
'c20':f"a group of tired, dirty, unshaven veteran American soldiers in M1 helmets sitting in a hedgerow eating, looking coldly at the viewer{NV}",
# P11 replacement system
'c21':f"a long line of new replacement soldiers in clean uniforms walking along a muddy road past tired veteran soldiers going the other way{NV}",
'c22':f"an American infantry officer in an M1 helmet reading a list by flashlight in a dark farmhouse room, maps on the table{IN}{ONE}{NV}",
'c23':f"{EDH} sitting alone in a muddy foxhole at dusk, looking around nervously, hedgerows and smoke in the distance{ONE}{NV}",
'c24':f"a row of steel M1 helmets resting on rifles stuck bayonet-down into the ground in a quiet French field at sunset, poppies{NV}",
# P12 letter four
'c25':f"French countryside in summer 1944 with green hedgerows, golden fields and a stone church in the distance, a ruined farmhouse with smoke on one side{NV}",
'c26':f"{EDH} and {SAL} sitting side by side about a meter apart in a deep foxhole, both eating from small tins, smiling slightly{NV}",
'c27':f"{SAL} asleep in a foxhole under a blanket with his mouth open, helmet tilted, dawn mist{ONE}{NV}",
'c28':f"{EDH} writing a letter with a pencil on his helmet resting on his knees in a foxhole, serious face, evening light{ONE}{NV}",
# P13 first combat
'c29':f"American soldiers in M1 helmets running bent low along a tall green Normandy hedgerow, smoke and dust rising, explosions far in the distance{NV}",
'c30':f"{EDH} pressed flat against a hedgerow bank firing an M1 Garand rifle into a dense green hedge, smoke, terrified face{NV}",
'c31':f"a German MG 42 machine gun position hidden in a dark hedgerow seen from far away, smoke puffs, muzzle flashes{NV}",
'c32':f"close view of trembling dirty hands of a young soldier holding an M1 Garand rifle, smoke drifting{NV}",
# P14 K-rations
'c33':f"three small waxed cardboard K-ration boxes on a muddy log with their contents spread out: small tins, biscuits, a fruit bar, gum, a tiny coffee packet, plain packaging with no printing{NV}",
'c34':f"{EDH} sitting on the edge of a foxhole eating cold canned meat from a small tin with a spoon, grey sky{ONE}{NV}",
'c35':f"American soldiers huddled around a tiny fire in a forest in autumn, warming hands, breath steaming, rifles leaning on trees{NV}",
# P15 trench foot
'c36':f"a foxhole half full of muddy rainwater in a dark forest in heavy autumn rain, a soldier in a raincoat sitting hunched inside it{ONE}{NV}",
'c37':f"close view of worn brown leather combat boots and muddy wet wool socks drying on a stick beside a foxhole in the rain{NV}",
'c38':f"an army field hospital tent, a medic examining the pale swollen bare feet of a soldier sitting on a cot{IN}{NV}",
'c39':f"{SAL} pulling a folded pair of dry wool socks out from inside his field jacket and handing them to {EDH}, rain, forest{NV}",
# P16 letter five
'c40':f"{ED} in a helmet writing a short letter by candlelight in a log-covered dugout in the forest, small Christmas card propped up{IN}{ONE}{NV}",
'c41':f"a cozy 1940s Ohio living room at Christmas, small decorated tree, a fruitcake on the table, an empty armchair, snow outside the window{IN}{NV}",
# P17 Bulge
'd01':f"a quiet snowy pine forest in the Ardennes before dawn, foxholes with logs, a few American soldiers asleep under snow-covered blankets, blue light{NV}",
'd02':f"the dark horizon of a snowy forest lit up by dozens of bright orange artillery muzzle flashes before dawn, seen from far away{NV}",
'd03':f"explosions bursting high in the tops of snowy pine trees, splinters and snow flying, American soldiers diving into foxholes below{NV}",
'd04':f"two grey German Tiger tanks with long guns advancing through deep snow at the edge of a forest, about twenty meters apart, seen from the front at a distance, exhaust smoke, falling snow",
'd05':f"{EDH} with a snowy blanket over his shoulders digging into frozen ground with a small folding shovel, falling snow, pine forest{ONE}{NV}",
'd06':f"American soldiers in white snow capes and M1 helmets walking in a line through deep snow in a pine forest, seen from the front, heavy snowfall{NV}",
# P18
'd07':f"a long column of American soldiers trudging through deep snow on a forest road, seen from far away, heavy snowfall, grey sky{NV}",
'd08':f"{SAL} lying wounded in the snow being lifted onto a stretcher by two army medics with red cross armbands, pine trees{NV}",
'd09':f"{EDH} kneeling alone in the snowy forest holding a crumpled pack of cigarettes in his gloved hand, staring at it, snow falling{ONE}{NV}",
'd10':f"a snowy Belgian village in ruins at dusk, broken roofs, a church steeple, smoke rising, footprints in the snow{NV}",
# P19 wounded
'd11':f"{ED} with his arm bandaged in a white sling lying in a clean hospital bed with white sheets in a long army hospital ward, nurses far behind{IN}{NV}",
'd12':f"an army nurse in a 1940s uniform bringing a tray of hot food to a wounded soldier sitting in a hospital bed{IN}{NV}",
'd13':f"close view of a purple heart-shaped medal with a golden border lying on a white hospital blanket{IN}{NV}",
'd14':f"{EDH} walking back alone along a snowy forest road toward the front with his rifle on his shoulder, smoke on the horizon{ONE}{NV}",
# P20 spring 1945
'd15':f"the wide Rhine river in spring 1945, a long pontoon bridge across it with tiny soldiers walking over, ruined town on the far bank{NV}",
'd16':f"a damaged German town street in spring 1945 with white sheets hanging from many windows, American soldiers walking carefully{NV}",
'd17':f"{EDH} standing silent with his helmet in his hand in front of a tall barbed wire fence and a wooden watchtower on a grey day, shocked face{ONE}{NV}",
'd18':f"American soldiers walking through a German forest in spring, fresh green leaves, sunlight, rifles slung{NV}",
# P21 VE day
'd19':f"American soldiers cheering and throwing helmets in the air on a sunny German village road in May 1945{NV}",
'd20':f"{EDH} sitting down in the middle of a sunny country road with his helmet off, eyes closed, smiling, exhausted{ONE}{NV}",
'd21':f"{ED} writing a short letter on his knee sitting on a stone wall in the spring sun, apple blossoms{ONE}{NV}",
# P22 point system
'd22':f"an army clerk at a desk in a tent stacked with paper forms and file boxes, soldiers waiting in a long line outside in the sun{IN}{NV}",
'd23':f"{ED} sitting on a cot counting on his fingers, the back of an envelope with small pencil marks on his knee{IN}{ONE}{NV}",
'd24':f"close view of a soldier's hands holding a worn envelope and a short pencil, scribbled tally marks, soft light{NV}",
# P23 irony
'd25':f"young American soldiers in clean uniforms standing guard at a checkpoint barrier in a ruined German city street in summer 1945{NV}",
'd26':f"soldiers with duffel bags boarding a grey troopship at a European harbor, cranes, summer haze, seen from far away",
'd27':f"a mushroom cloud rising far away over the ocean horizon at dawn, seen from a quiet beach, eerie light{NV}",
'd28':f"a crowd of happy American soldiers with duffel bags at a harbor waving their caps, a big grey troopship behind{NV}",
# P24 home
'd29':f"the Statue of Liberty seen from the deck of a crowded troopship at dawn, soldiers at the rail looking at it{NV}",
'd30':f"a 1940s train station platform in Ohio in December snow, steam from a locomotive far behind, a mother in a coat running toward a young soldier with a duffel bag",
'd31':f"a mother in a winter coat and hat embracing {ED} in an army overcoat on a snowy station platform, eyes closed{NV}",
'd32':f"{ED} in an army overcoat standing at the open front door of a small wooden Ohio house at night, warm light inside, snow{ONE}{NV}",
# P25 GI Bill
'd33':f"President Franklin Roosevelt seen from far away sitting at a big desk signing a document with officials standing behind, 1944 office{IN}{NV}",
'd34':f"{ED} in a civilian jacket filling out a printed form at a kitchen table with a fountain pen, morning light{IN}{ONE}{NV}",
'd35':f"a crowded 1946 college lecture hall full of young men in jackets, many older veterans, a professor at the front, autumn light{IN}{NV}",
'd36':f"{ED} in a sweater and tie carrying books walking across a leafy college campus in autumn, brick buildings{NV}",
# P26 meaning
'd37':f"a huge crowd of young American soldiers in olive uniforms seen from above on a parade ground, endless rows{NV}",
'd38':f"rows of white marble crosses in a green American military cemetery in Europe under a soft evening sky, trees{NV}",
'd39':f"a 1950s American suburb street with small new houses, young fathers mowing lawns, children playing, sunny{NV}",
'd40':f"an old man with white hair sitting quietly on a porch at sunset holding a faded army photograph, no flags{ONE}{NV}",
# P27 end
'd41':f"an old shoebox of folded letters and a small photo of a young soldier on a dusty attic floor, sunbeam from a window{IN}{NV}",
'd42':f"American prisoners of war in worn uniforms standing behind a barbed wire fence in a snowy prison camp with wooden huts and a watchtower, grey winter{NV}",
'd43':f"{EDH} seen from the side standing on a hill looking at a sunset over a European valley, wind in the grass{ONE}{NV}",
}
I=lambda n:('img',n)
S=lambda n,l,s='':('stat',n,l,s)
T=lambda t,s='':('title',t,s)
M=lambda m:('map',m)
C=lambda d:('info',d)
P={
0:[I('z01'),I('z02'),I('z03'),I('z04'),T("YOU'RE 18 AND DRAFTED",'YOUR LIFE AS A GI IN WORLD WAR II'),I('z05')],
1:[I('a01'),I('a02'),I('a03'),S('10,000,000+','AMERICAN MEN DRAFTED','1940–1946'),I('a04'),C({"k":"bars","title":"WHO FOUGHT? · U.S. MILITARY IN WWII","unit":"%","items":[["DRAFTEES",61.2],["VOLUNTEERS",38.8]],"note":"SOURCE: NATIONAL WWII MUSEUM"}),I('a05')],
2:[I('a06'),I('a07'),I('a08'),S('4 IN 10','MEN EXAMINED WERE TURNED AWAY','BAD TEETH · EYESIGHT · FLAT FEET'),I('a09')],
3:[T('LETTER ONE','DEAR MOM · FEBRUARY 1943'),I('a10'),I('a11'),I('a12')],
4:[I('b01'),I('b02'),I('b03'),S('103 HOURS','WITH THE M1 RIFLE','CAMP WHEELER, GEORGIA · BAYONET: 16 HOURS'),I('b04'),I('b05'),I('b06'),I('b07')],
5:[S('$50','A MONTH · PRIVATE\'S PAY','FROM JUNE 1942'),I('b08'),I('b09'),I('b10'),I('b11')],
6:[T('LETTER TWO','DEAR DAD · SUMMER 1943'),I('b12'),I('b13'),I('b14')],
7:[I('c01'),I('c02'),M('atlantic'),I('c03'),S('16,683','PEOPLE ON ONE VOYAGE','QUEEN MARY · JULY 1943'),I('c04'),I('c05'),I('c06')],
8:[T('LETTER THREE','DEAR MOM · ENGLAND, 1943'),I('c07'),I('c08'),I('c09'),I('c10')],
9:[I('c11'),I('c12'),I('c13'),C({"k":"bars","title":"150,000 LETTERS","unit":" SACKS","items":[["ORDINARY MAIL",37],["V-MAIL",1]],"note":"SOURCE: SMITHSONIAN NATIONAL POSTAL MUSEUM"}),I('c14'),I('c15')],
10:[M('channel'),I('c16'),I('c17'),I('c18'),I('c19'),I('c20')],
11:[I('c21'),I('c22'),I('c23'),C({"k":"compare","title":"HOW MEN JOINED THE FIGHT","left":"A UNIT","right":"A REPLACEMENT","rows":[["Trained","together","alone"],["Arrived","with friends","among strangers"],["Knew the men","for months","for hours"]]}),I('c24')],
12:[T('LETTER FOUR','DEAR MOM · FRANCE, 1944'),I('c25'),I('c26'),I('c27'),I('c28')],
13:[I('c29'),I('c30'),I('c31'),I('c32')],
14:[I('c33'),S('≈2,800','CALORIES A DAY','THREE K-RATION MEALS'),I('c34'),I('c35')],
15:[I('c36'),I('c37'),S('17,500','CASES OF TRENCH FOOT','U.S. ARMY IN EUROPE · BY DEC. 12, 1944'),I('c38'),I('c39')],
16:[T('LETTER FIVE','DEAR MOM · DECEMBER 1944'),I('c40'),I('c41')],
17:[I('d01'),I('d02'),M('bulge'),I('d03'),I('d04'),I('d05'),I('d06')],
18:[I('d07'),S('≈75,000','AMERICAN CASUALTIES','BATTLE OF THE BULGE · 19,000+ KILLED'),I('d08'),I('d09'),I('d10')],
19:[T('LETTER SIX','DEAR MOM · JANUARY 1945'),I('d11'),I('d12'),I('d13'),I('d14')],
20:[I('d15'),I('d16'),I('d17'),I('d18')],
21:[I('d19'),I('d20'),T('LETTER SEVEN','DEAR MOM · MAY 1945'),I('d21')],
22:[I('d22'),C({"k":"compare","title":"THE POINT SYSTEM · 1945","left":"POINTS","right":"EDDIE","rows":[["Month in uniform","1","27"],["Month overseas","1","19"],["Combat star","5","20"],["Purple Heart","5","5"],["TOTAL · NEEDED 85","","71"]]}),I('d23'),I('d24')],
23:[I('d25'),I('d26'),I('d27'),I('d28')],
24:[I('d29'),C({"k":"timeline","title":"EDDIE'S WAR","items":[["1943","Drafted at 18"],["1943","Queen Mary to Britain"],["1944","France · the Bulge"],["1945","Germany · home"]]}),I('d30'),I('d31'),I('d32')],
25:[T('LETTER EIGHT','THE GI BILL · 1946'),I('d33'),I('d34'),S('≈8,000,000','VETERANS USED ITS EDUCATION BENEFITS','THE GI BILL · SIGNED JUNE 22, 1944'),I('d35'),I('d36')],
26:[I('d37'),I('d38'),S('407,316','AMERICAN MILITARY DEAD','WORLD WAR II'),I('d39'),I('d40')],
27:[I('d41'),I('d42'),I('d43'),('end',)],
}
used=[x[1] for v in P.values() for x in v if x[0]=='img']
assert len(used)==len(set(used)) and set(used)==set(IMG), (set(IMG)^set(used))
