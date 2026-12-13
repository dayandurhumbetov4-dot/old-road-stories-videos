import json,base64,subprocess,sys,concurrent.futures as cf,os
ACC='730ec75abe2ad7896761044e0fe13196'; TOK=os.environ['CF_TOK']
STYLE=', painterly digital illustration for an animated YouTube story, visible soft brush texture, cinematic lighting, rich but calm colors, empty scene, no people, no animals, no text, wide 16:9 background'
BG={
 'forest':'snowy pine forest at dawn, soft pink and orange sunrise glow between tall dark pine trees, cold blue shadows on deep snow, gentle mist, an open flat snowy path running across the whole foreground from left to right',
 'closeup':'low ground-level view of smooth untouched snow in a pine forest at dawn, blurred pine trunks in the background, soft pink morning light, flat snow surface filling the lower half of the image',
 'clearing':'small quiet snowy clearing in a forest of pines and birches in the early morning, warm golden sun rays through light mist, blue shadows, flat snowy ground in the foreground center',
 'ridge':'snowy mountain ridge at sunrise, golden sun low on the horizon, vast misty valley and distant peaks below, pink and orange clouds, flat snowy rocky ledge across the foreground',
 'snow':'winter night in a snowy pine forest clearing, distant snowy mountains under a huge pale full moon, cold teal and deep blue palette, soft moonlight on the snow, faint mist between trees, open snowy ground in the foreground center',
 'cave':'inside a small rocky cave shelter at night, rough stone walls lit by warm orange firelight from below, dark blue night visible through the cave mouth in the background, flat sandy floor in the foreground center',
 'hill':'rocky hilltop at night under an enormous glowing full moon and many stars, silhouettes of distant mountain ranges, deep blue and violet sky with a faint warm glow on the horizon, flat rocky ledge in the foreground',
}
def gen(k):
  for a in range(3):
    r=subprocess.run(['curl','-s','-m','150','-X','POST',f'https://api.cloudflare.com/client/v4/accounts/{ACC}/ai/run/@cf/black-forest-labs/flux-2-klein-4b','-H',f'Authorization: Bearer {TOK}','--form-string',f'prompt={BG[k]}{STYLE}','-F','width=1536','-F','height=864'],capture_output=True,text=True)
    try: open(f'bg/{k}.jpg','wb').write(base64.b64decode(json.loads(r.stdout)['result']['image'])); return k,'ok'
    except Exception: err=r.stdout[:300]
  return k,'FAIL '+err
with cf.ThreadPoolExecutor(3) as ex:
  for k,s in ex.map(gen,sys.argv[1:] or list(BG)): print(k,s)
