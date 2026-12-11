import sys, os, cv2, numpy as np
src, out, per = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 12
fs = sorted(f for f in os.listdir(src) if f.endswith('.jpg'))
os.makedirs(out, exist_ok=True)
for k in range(0, len(fs), per):
    tiles = []
    for f in fs[k:k + per]:
        im = cv2.resize(cv2.imread(os.path.join(src, f)), (640, 360))
        cv2.putText(im, f[:-4], (8, 352), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 255, 255), 2)
        tiles.append(im)
    while len(tiles) % 3: tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]
    cv2.imwrite(f'{out}/s{k // per:02d}.jpg', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 75])
