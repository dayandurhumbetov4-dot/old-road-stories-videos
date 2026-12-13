import json,base64,subprocess,sys,concurrent.futures as cf,os
ACC='730ec75abe2ad7896761044e0fe13196'; TOK=os.environ['CF_TOK']
STYLE=', painterly digital illustration for an animated YouTube story, visible soft brush texture, cinematic lighting, rich but calm colors, empty scene, no people, no animals, no text, tall vertical 9:16 background'
BG={
 'v_forest':'dark snowy pine forest at night, cold blue moonlight falling through the trees, faint mist, deep shadows, open flat snowy ground in the lower third',
 'v_ridge':'rocky cliff edge at night overlooking a vast snowy valley and distant mountains, huge full moon and stars in the upper part of the sky, flat rock outcrop in the lower third',
 'v_sierra':'rugged dry Mediterranean mountain range at dusk, cork oaks and scrub, rocky slopes, warm orange and violet sky, a small dark cave entrance in rock on the left, open flat rocky ground in the lower third',
 'v_village':'grassy mountain ledge at blue hour overlooking a tiny village with warm glowing lights far below in the valley, pine trees at the sides, open flat grassy ledge in the lower third',
 'v_split':'forest edge at twilight, on the left side distant warm village lights glowing in the valley, on the right side a dark wild pine forest, a dirt path between them in the lower third'}
def gen(k):
  for a in range(3):
    r=subprocess.run(['curl','-s','-m','150','-X','POST',f'https://api.cloudflare.com/client/v4/accounts/{ACC}/ai/run/@cf/black-forest-labs/flux-2-klein-4b','-H',f'Authorization: Bearer {TOK}','--form-string',f'prompt={BG[k]}{STYLE}','-F','width=864','-F','height=1536'],capture_output=True,text=True)
    try: open(f'bg/{k}.jpg','wb').write(base64.b64decode(json.loads(r.stdout)['result']['image'])); return k,'ok'
    except Exception: err=r.stdout[:300]
  return k,'FAIL '+err
with cf.ThreadPoolExecutor(3) as ex:
  for k,s in ex.map(gen,sys.argv[1:] or list(BG)): print(k,s)
