S=sfx
MU=-31dB; WI=-36dB; SH=-10dB; FI=-33dB; WH=-20dB; BO=-14dB; HO=-24dB; TI=-17dB
BGF="[2:a]aresample=48000,atrim=0:25.5,volume=$MU,afade=t=in:d=1.5,afade=t=out:st=24.3:d=1.2[mu];[3:a]aresample=48000,atrim=0:8.6,volume=$WI,afade=t=in:d=0.8,afade=t=out:st=7.8:d=0.8[wi];[4:a]aresample=48000,volume=$SH,adelay=7900|7900[sh];[5:a]aresample=48000,atrim=0:9.6,volume=$FI,afade=t=in:d=0.5,afade=t=out:st=9.0:d=0.6,adelay=8000|8000[fi];[9:a]aresample=48000,volume=$WH,adelay=16900|16900[wh];[6:a]aresample=48000,volume=$BO,afade=t=out:st=0.4:d=0.8,adelay=17350|17350[bo];[7:a]aresample=48000,volume=$HO,afade=t=out:st=0.6:d=0.9,adelay=17450|17450[ho];[8:a]aresample=48000,volume=$TI,adelay=21000|21000[ti];[mu][wi][sh][fi][wh][bo][ho][ti]amix=inputs=8:normalize=0,apad=whole_dur=25.5"
IN="-i vo.wav -i $S/hope.mp3 -i $S/wind0.mp3 -i $S/shatter0.mp3 -i $S/fire0.mp3 -i $S/boom0.mp3 -i $S/howl0.mp3 -i $S/boom1.mp3 -i $S/whoosh0.mp3"
if [ "$1" = check ]; then
 ffmpeg -y -v error -f lavfi -i anullsrc=r=48000:cl=mono -t 25.5 $IN -filter_complex "[1:a]aresample=48000,volume=2.0,adelay=500|500,apad=whole_dur=25.5,atrim=0:25.5[vo];$BGF,atrim=0:25.5[bg]" -map "[vo]" -ac 1 -ar 16000 vo_chk.wav -map "[bg]" -ac 1 -ar 16000 bg_chk.wav
else
 ffmpeg -y -v error -i video_noaudio.mp4 $IN -filter_complex "[1:a]aresample=48000,volume=2.0,adelay=500|500,apad=whole_dur=25.5,asplit=2[vo1][vo2];$BGF[bg];[bg][vo1]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300[bgd];[vo2][bgd]amix=inputs=2:normalize=0,alimiter=limit=0.89,atrim=0:25.5[aout]" -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k RaisedByTales_StyleTest.mp4
fi
