# Kadr siyahısı: hər hissə (p1..p8) üçün kadrlar; "w" = hissə daxilində nisbi uzunluq.
# aktyor: (növ, parametrlər). növ: human / wolf / deer / coat. vx = saniyədə üfüqi hərəkət (px).
H, W, D = 'human', 'wolf', 'deer'

def pack(y=650, s=0.8, pose='trot', vx=60, x0=150):
    furs = ['gray', 'dark', 'light', 'gray', 'brown', 'dark']
    return [(W, dict(x=x0 + i * 170 + (i % 2) * 40, y=y + (i % 2) * 18, s=s - (i % 2) * 0.06, fur=furs[i], pose=pose, vx=vx, seed=i * 1.3)) for i in range(6)]

P = {
'p1': [
  dict(w=3, bg='forest_moon', z=(1.15, 1.0), actors=pack(pose='run', vx=140, x0=-400) + [(H, dict(x=-150, y=690, s=0.75, look='wildkid', pose='allfours', vx=140))], fx='night'),
  dict(w=2, bg='clearing_moon', z=(1.0, 1.08), actors=[(W, dict(x=260, y=680, s=1.0, fur='gray', pose='stand', seed=1)), (H, dict(x=560, y=690, s=0.85, look='wildkid', pose='allfours')), (W, dict(x=900, y=690, s=0.95, fur='dark', pose='stand', face=-1, seed=2))], fx='night'),
  dict(w=3, bg='clearing_moon', z=(1.05, 1.15), actors=[(D, dict(x=980, y=610, s=0.6, face=-1, lift=True))], fx='night'),
  dict(w=3, bg='forest_moon', z=(1.0, 1.06), actors=pack(pose='sniff', vx=25, s=0.75, x0=80), fx='night'),
  dict(w=3, bg='clearing_moon', z=(1.0, 1.1), actors=[(H, dict(x=640, y=700, s=1.15, look='wildkid', pose='crouch', mood='calm'))], fx='night'),
  dict(w=3, bg='village', z=(1.0, 1.08), actors=[(H, dict(x=640, y=700, s=1.0, look='wildteen', pose='stand', mood='scared'))]),
  dict(w=3, bg='howl_night', z=(1.0, 1.12), actors=[(W, dict(x=520, y=640, s=0.9, fur='gray', pose='howl')), (H, dict(x=760, y=650, s=0.8, look='wildkid', pose='crouch'))], title='WHAT IF YOU WERE\nRAISED BY WOLVES?', fx='night'),
],
'p2': [
  dict(w=3, bg='hut_pasture', z=(1.12, 1.0), actors=[(H, dict(x=760, y=690, s=0.9, look='father', pose='stand', mood='happy')), (H, dict(x=880, y=700, s=0.9, look='toddler', pose='stand', mood='happy', face=-1))], label='THE MOUNTAINS · SUMMER'),
  dict(w=3, bg='hut_pasture', z=(1.0, 1.06), actors=[(H, dict(x=400, y=700, s=0.85, look='father', pose='walk', vx=20)), (H, dict(x=520, y=705, s=0.85, look='toddler', pose='walk', vx=20))]),
  dict(w=3, bg='storm', z=(1.0, 1.1), actors=[(H, dict(x=250, y=700, s=0.85, look='father', pose='run', vx=70))], fx='rain'),
  dict(w=3, bg='storm', z=(1.08, 1.0), actors=[(H, dict(x=700, y=700, s=0.9, look='toddler', pose='walk', vx=-30, face=-1, mood='scared'))], fx='rain'),
  dict(w=3, bg='deep_pines', z=(1.0, 1.15), actors=[(H, dict(x=640, y=690, s=0.7, look='toddler', pose='stand', mood='sad'))]),
  dict(w=4, bg='deep_pines', z=(1.15, 1.05), actors=[(H, dict(x=640, y=700, s=1.1, look='toddler', pose='crouch', mood='sad'))], label='REALITY CHECK'),
  dict(w=3, bg='fallen_tree', z=(1.0, 1.1), actors=[], fx='night'),
],
'p3': [
  dict(w=3, bg='den_entrance', z=(1.0, 1.08), actors=[(W, dict(x=640, y=690, s=1.0, fur='light', pose='stand', mood='sad'))], fx='night'),
  dict(w=3, bg='fallen_tree', z=(1.08, 1.0), actors=[(H, dict(x=360, y=700, s=0.8, look='toddler', pose='crouch', mood='scared')), (W, dict(x=1000, y=700, s=0.9, fur='light', pose='trot', vx=-60, face=-1))], fx='night'),
  dict(w=3, bg='fallen_tree', z=(1.0, 1.12), actors=[(H, dict(x=500, y=700, s=0.85, look='toddler', pose='crouch', mood='surprised')), (W, dict(x=760, y=700, s=0.95, fur='light', pose='sniff', face=-1))], fx='night'),
  dict(w=3, bg='fallen_tree', z=(1.0, 1.06), actors=[(W, dict(x=640, y=690, s=1.0, fur='light', pose='lie')), (H, dict(x=300, y=695, s=0.75, look='toddler', pose='crouch', mood='sleep'))], fx='night'),
  dict(w=4, card='skeptic'),
  dict(w=4, card='adoption'),
  dict(w=3, bg='den_entrance', z=(1.0, 1.1), actors=[(W, dict(x=500, y=690, s=0.95, fur='light', pose='trot', vx=50)), (H, dict(x=330, y=700, s=0.7, look='toddler', pose='stand', vx=50))], fx='night'),
  dict(w=4, bg='den_inside', z=(1.0, 1.1), actors=[(W, dict(x=700, y=650, s=1.0, fur='light', pose='lie')), (H, dict(x=380, y=655, s=0.75, look='toddler', pose='crouch', mood='sleep'))]),
],
'p4': [
  dict(w=3, bg='spring_forest', z=(1.1, 1.0), actors=pack(pose='trot', vx=50, s=0.7, x0=-50) + [(H, dict(x=150, y=700, s=0.7, look='wildkid', pose='allfours', vx=50))], label='SEVERAL YEARS LATER'),
  dict(w=4, card='alpha'),
  dict(w=4, card='family'),
  dict(w=3, bg='spring_forest', z=(1.0, 1.08), actors=[(W, dict(x=380, y=680, s=0.9, fur='gray', pose='stand')), (W, dict(x=900, y=690, s=0.9, fur='dark', pose='stand', face=-1)), (H, dict(x=640, y=700, s=0.75, look='wildkid', pose='crouch', mood='happy'))]),
  dict(w=4, bg='spring_forest', z=(1.0, 1.1), actors=[(W, dict(x=360, y=690, s=0.95, fur='dark', pose='stand')), (W, dict(x=900, y=690, s=0.85, fur='light', pose='stand', face=-1)), (H, dict(x=640, y=700, s=0.75, look='wildkid', pose='crouch'))], card_over='signals'),
  dict(w=3, bg='berries', z=(1.0, 1.08), actors=[(H, dict(x=600, y=700, s=0.8, look='wildkid', pose='allfours')), (W, dict(x=900, y=700, s=0.8, fur='gray', pose='sniff', face=-1))]),
  dict(w=3, bg='snow_ridge', z=(1.08, 1.0), actors=[(H, dict(x=-100, y=700, s=0.75, look='wildkid', pose='allfours', vx=110))] + pack(pose='run', vx=150, s=0.7, x0=-700)[:3], fx='snow'),
  dict(w=3, bg='berries', z=(1.0, 1.1), actors=[(H, dict(x=640, y=700, s=0.85, look='wildkid', pose='crouch', mood='sad'))]),
  dict(w=4, bg='howl_night', z=(1.0, 1.12), actors=[(W, dict(x=330, y=650, s=0.8, fur='gray', pose='howl')), (W, dict(x=520, y=670, s=0.85, fur='dark', pose='howl', seed=1)), (H, dict(x=720, y=670, s=0.75, look='wildkid', pose='crouch', mood='surprised')), (W, dict(x=950, y=660, s=0.8, fur='light', pose='howl', face=-1, seed=2))], fx='night'),
],
'p5': [
  dict(w=3, bg='sierra', z=(1.12, 1.0), actors=[], label='SIERRA MORENA, SPAIN · c. 1953'),
  dict(w=4, bg='sierra', z=(1.0, 1.08), actors=[(H, dict(x=560, y=700, s=0.85, look='oldman', pose='walk', vx=25)), (H, dict(x=680, y=705, s=0.62, look='teen', pose='walk', vx=25, mood='sad'))], label='MARCOS RODRÍGUEZ PANTOJA, AGE 7'),
  dict(w=3, bg='sierra', z=(1.05, 1.15), actors=[(H, dict(x=640, y=700, s=0.65, look='teen', pose='stand', mood='sad'))], label='ALONE · ABOUT 12 YEARS'),
  dict(w=4, card='marcos_claim'),
  dict(w=4, card='verify'),
  dict(w=3, card='film'),
  dict(w=4, bg='sierra', z=(1.0, 1.1), actors=[(H, dict(x=400, y=700, s=0.9, look='guard', pose='walk', vx=40)), (H, dict(x=840, y=700, s=1.0, look='wildadult', pose='stand', mood='scared', face=-1))], label='1965 · FOUND AT AGE 19'),
],
'p6': [
  dict(w=3, bg='snow_ridge', z=(1.0, 1.08), actors=[(H, dict(x=420, y=700, s=0.85, look='hunter1', pose='walk', vx=50)), (H, dict(x=120, y=700, s=0.85, look='hunter2', pose='walk', vx=50))], fx='snow'),
  dict(w=3, bg='snow_ridge', z=(1.0, 1.15), actors=[(H, dict(x=640, y=700, s=1.0, look='hunter1', pose='point', mood='surprised'))], fx='snow'),
  dict(w=3, bg='snow_ridge', z=(1.08, 1.0), actors=[(H, dict(x=560, y=700, s=0.8, look='wildkid', pose='crouch', mood='surprised')), (W, dict(x=820, y=700, s=0.85, fur='gray', pose='run', vx=110))], fx='snow'),
  dict(w=3, bg='mountain_path', z=(1.0, 1.08), actors=[(H, dict(x=330, y=700, s=0.9, look='hunter1', pose='walk', vx=40)), (H, dict(x=640, y=700, s=0.9, look='hunter2', pose='hold', vx=40))], fx='snow'),
  dict(w=3, bg='howl_night', z=(1.0, 1.1), actors=[(W, dict(x=640, y=650, s=0.9, fur='gray', pose='howl'))], fx='night'),
  dict(w=3, bg='village', z=(1.1, 1.0), actors=[(H, dict(x=640, y=700, s=0.9, look='wildkid', pose='crouch', mood='scared')), (H, dict(x=330, y=700, s=0.9, look='villager1', pose='point', mood='surprised')), (H, dict(x=980, y=700, s=0.9, look='villager2', pose='stand', face=-1, mood='surprised'))]),
  dict(w=3, bg='clinic', z=(1.0, 1.08), actors=[(H, dict(x=500, y=700, s=1.0, look='doctor', pose='stand', mood='calm')), (H, dict(x=760, y=700, s=0.9, look='wildkid', pose='crouch', mood='scared', face=-1))]),
  dict(w=4, card='newspaper'),
],
'p7': [
  dict(w=3, bg='bedroom_day', z=(1.0, 1.08), actors=[(H, dict(x=640, y=700, s=0.95, look='wildkid', pose='crouch', mood='scared'))], title='LEARNING TO BE HUMAN'),
  dict(w=3, bg='bedroom_day', z=(1.0, 1.06), actors=[(H, dict(x=640, y=700, s=1.0, look='wildteen', pose='walk', vx=15, mood='sad'))]),
  dict(w=3, bg='kitchen', z=(1.0, 1.08), actors=[(H, dict(x=640, y=700, s=1.0, look='wildteen', pose='sit', mood='calm'))]),
  dict(w=3, bg='classroom', z=(1.08, 1.0), actors=[(H, dict(x=640, y=700, s=1.0, look='wildteen', pose='stand', mood='sad'))], label='LANGUAGE'),
  dict(w=4, bg='study', z=(1.0, 1.08), actors=[(H, dict(x=640, y=700, s=1.0, look='professor', pose='stand', mood='calm'))], label='ERIC LENNEBERG · NEUROSCIENTIST'),
  dict(w=5, card='critical'),
  dict(w=3, bg='classroom', z=(1.0, 1.1), actors=[(H, dict(x=500, y=700, s=1.0, look='wildteen', pose='stand', mood='calm')), (H, dict(x=850, y=700, s=1.0, look='villager2', pose='point', face=-1, mood='happy'))], words=True),
  dict(w=3, bg='galicia', z=(1.1, 1.0), actors=[(H, dict(x=200, y=710, s=0.55, look='adult', pose='walk', vx=35))], label='GALICIA, SPAIN'),
  dict(w=4, card='three_lives'),
],
'p8': [
  dict(w=4, bg='forest_moon', z=(1.0, 1.08), actors=[(W, dict(x=420, y=680, s=0.9, fur='light', pose='lie')), (H, dict(x=760, y=690, s=0.8, look='wildkid', pose='crouch', mood='happy'))], fx='night'),
  dict(w=3, bg='village', z=(1.0, 1.1), actors=[(H, dict(x=640, y=700, s=1.0, look='adult', pose='stand', mood='sad')), (H, dict(x=120, y=700, s=0.9, look='villager1', pose='walk', vx=25)), (H, dict(x=1160, y=700, s=0.9, look='villager3', pose='walk', vx=-25, face=-1))]),
  dict(w=4, card='marcos_end'),
  dict(w=3, bg='howl_night', z=(1.0, 1.08), actors=[(W, dict(x=900, y=640, s=0.8, fur='gray', pose='stand', face=-1)), (H, dict(x=420, y=670, s=0.85, look='adult', pose='stand', mood='sad'))], fx='night'),
  dict(w=3, bg='room_night', z=(1.0, 1.08), actors=[(H, dict(x=820, y=700, s=1.0, look='adult', pose='stand', mood='calm', face=-1))]),
  dict(w=3, bg='window_night', z=(1.0, 1.12), actors=[], fx='howl_text'),
  dict(w=3, bg='window_night', z=(1.12, 1.2), actors=[(H, dict(x=640, y=760, s=1.15, look='adult', pose='window', mood='back'))]),
  dict(w=3, bg='window_night', z=(1.2, 1.3), actors=[(H, dict(x=640, y=760, s=1.15, look='adult', pose='window', mood='back'))], title='DO YOU GO BACK?'),
  dict(w=3, card='endcard'),
],
}

P['p4b'] = [
  dict(w=3, bg='snow_ridge', z=(1.0, 1.1), actors=[(H, dict(x=640, y=700, s=0.85, look='wildkid', pose='crouch', mood='sad'))], fx='snow', label='WINTER'),
  dict(w=3, bg='snow_ridge', z=(1.08, 1.0), actors=[(W, dict(x=400, y=700, s=0.85, fur='dark', pose='sniff')), (H, dict(x=700, y=700, s=0.8, look='wildkid', pose='crouch', mood='calm'))], fx='snow'),
  dict(w=4, bg='den_inside', z=(1.0, 1.1), actors=[(W, dict(x=420, y=660, s=0.9, fur='gray', pose='lie')), (W, dict(x=860, y=660, s=0.9, fur='light', pose='lie', face=-1, seed=1)), (H, dict(x=640, y=665, s=0.75, look='wildkid', pose='crouch', mood='sleep'))]),
]
P['p6b'] = [
  dict(w=3, bg='room_night', z=(1.0, 1.08), actors=[(H, dict(x=960, y=700, s=0.9, look='wildkid', pose='crouch', mood='calm', face=-1))]),
  dict(w=3, bg='room_night', z=(1.1, 1.18), actors=[(H, dict(x=960, y=700, s=0.9, look='wildkid', pose='crouch', mood='surprised', face=-1))]),
  dict(w=3, bg='village', z=(1.0, 1.1), actors=[], fx='deepnight'),
]
ORDER = ['p1', 'p2', 'p3', 'p4', 'p4b', 'p5', 'p6', 'p6b', 'p7', 'p8']

AT = {
 'p1': ['', 'They are not dogs', 'Ahead of you', 'The pack spreads out', 'But how does a human', 'And if one day', 'What if you were raised'],
 'p2': ['', 'One afternoon', 'The sheep scatter', 'And you, a small boy', 'By the time the rain', 'Now, here is the first', 'And on the second night'],
 'p3': ['', 'When she finds you', 'She sniffs you', 'And then she lies down', 'Is this realistic', 'But a grieving mother', 'She pulls you to the den', 'You sleep pressed'],
 'p4': ['', 'You have probably heard', 'A wild pack is simply', 'So you learn the family rules', 'You learn that flattened ears', 'Your body changes too', 'You run barefoot', 'but you learn other tricks', 'And every night'],
 'p4b': ['', 'So you learn to stay close', 'and to sleep curled up'],
 'p5': ['', 'Around 1953', 'Not long afterwards', 'Marcos later said', 'Some researchers think', 'His life later inspired', 'What makes his case'],
 'p6': ['', 'They follow them to a ridge', 'The wolf runs', 'They throw a coat', 'while somewhere behind you', 'In the village', 'A doctor examines you', 'The newspapers love you'],
 'p6b': ['', 'Every few hours', 'The village is never truly silent'],
 'p7': ['', 'You learn to stand upright', 'You learn to eat with a spoon', 'But one skill refuses', 'Here is why', 'The idea is that', 'So you learn words', 'Marcos was luckier', 'But he once said'],
 'p8': ['', 'It was human society', 'In 2018', 'As for you', 'You live in a small room', 'And one winter night', 'You stand at the open window', 'Do you go back', 'Tell me in the comments'],
}
