set -e
T=$(python3 -c "import json;print(round(sum(s['dur'] for s in json.load(open('seq.json'))),3))")
ffmpeg -v error -y -i sfx/Unanswered_Questions.mp3 -i sfx/Despair_and_Triumph.mp3 -i sfx/Heroic_Age.mp3 -i sfx/Long_Note_Four.mp3 -filter_complex "[0][1]acrossfade=d=4[a];[a][2]acrossfade=d=4[b];[b][3]acrossfade=d=4,atrim=0:$T,afade=t=out:st=$(python3 -c "print($T-5)"):d=5,volume=0.16[m]" -map "[m]" -ar 48000 -ac 2 aud/music.wav
ffmpeg -v error -y -i aud/vo.wav -i aud/music.wav -filter_complex "[0]aresample=48000,pan=stereo|c0=c0|c1=c0,volume=2.0[v];[v][1]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.95,atrim=0:$T[o]" -map "[o]" -c:a pcm_s16le aud/mix.wav
ffmpeg -v error -i aud/mix.wav -af volumedetect -f null - 2>&1 | grep -E "mean|max"
