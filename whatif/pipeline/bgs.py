import json,base64,subprocess,sys,os,concurrent.futures as cf
import os
ACC=os.environ['CF_ACCOUNT_ID']; TOK=os.environ['CF_API_TOKEN']
STYLE=', flat 2D vector cartoon illustration, muted cinematic colors, soft lighting, simple clean shapes, empty scene, no people, no humans, no animals, no text, no letters, wide 16:9 background'
BG={
 'forest_moon':'pine forest at night under a big full moon, moonlit forest floor in the foreground, blue tones',
 'clearing_moon':'moonlit open forest clearing surrounded by pine trees at night, flat ground in foreground, blue tones',
 'hut_pasture':'small old stone shepherd hut on a green mountain pasture at the edge of a pine forest, sunny summer afternoon, mountains in background',
 'storm':'dark storm clouds over a mountain pasture, heavy rain, gloomy grey light, pine forest edge',
 'deep_pines':'deep dark pine forest after rain, wet ground, mist between tree trunks, gloomy',
 'fallen_tree':'big fallen tree trunk on the forest floor at night, dark pine forest, cold blue moonlight',
 'den_entrance':'entrance of a wolf den dug under tree roots and rocks on a forest hillside at night',
 'den_inside':'inside a small earthy underground den, warm dim light from the entrance, roots on the ceiling, soft dry leaves on the floor',
 'spring_forest':'sunny spring forest with pine and oak trees, green grass, wildflowers, open ground in foreground',
 'snow_ridge':'snowy mountain ridge in winter, pine trees covered in snow, overcast sky, open snowy ground in foreground',
 'berries':'forest stream with berry bushes and mossy rocks, dappled sunlight',
 'howl_night':'rocky hilltop at night under a huge full moon and stars, silhouette of distant mountains, open rocky ground in foreground',
 'sierra':'dry mountains of southern Spain, Sierra Morena, cork oak trees, rocky hills, warm golden light, wide landscape',
 'village':'street of a small old Spanish mountain village in the 1960s, white houses, cobblestones, daytime',
 'room_night':'small simple village bedroom at night, wooden bed, window showing dark mountains, warm lamp light',
 'clinic':'old 1960s doctor examination room, examination table, cabinet, white walls',
 'bedroom_day':'simple bedroom in an old village house, wooden bed with blanket, morning light from window',
 'kitchen':'rustic old village kitchen, wooden table with bowls and spoons, stove, warm light',
 'classroom':'old village schoolroom in the 1960s, empty blackboard, wooden desks, daylight',
 'study':'old scientist study, bookshelves, desk with papers and a lamp, 1960s',
 'galicia':'green misty hills with a small stone village in Galicia, northern Spain, rainy soft light',
 'window_night':'view through an open window of a small room at night, snowy mountains under the moon outside, warm room light',
 'mountain_path':'steep mountain path going down through snowy pine forest toward a distant village, dusk',
 'newspaper_desk':'old wooden desk with a coffee cup and a 1960s lamp, top-down warm light, empty surface',
}
def gen(k):
    out=f'/tmp/wolf/bg/{k}.jpg'
    if os.path.exists(out) and os.path.getsize(out)>10000: return k,'skip'
    for a in range(3):
        r=subprocess.run(['curl','-s','-m','150','-X','POST',f'https://api.cloudflare.com/client/v4/accounts/{ACC}/ai/run/@cf/black-forest-labs/flux-2-klein-4b','-H',f'Authorization: Bearer {TOK}','--form-string',f'prompt={BG[k]}{STYLE}','-F','width=1280','-F','height=720'],capture_output=True,text=True)
        try:
            open(out,'wb').write(base64.b64decode(json.loads(r.stdout)['result']['image'])); return k,'ok'
        except Exception: err=r.stdout[:200]
    return k,'FAIL '+err
keys=sys.argv[1:] or list(BG)
with cf.ThreadPoolExecutor(4) as ex:
    for k,s in ex.map(gen,keys): print(k,s)
