set -e
cd scn
ffmpeg -v error -y -i video.mp4 -c:v libx264 -preset medium -b:v 900k -pass 1 -passlogfile p2 -an -f mp4 /dev/null
ffmpeg -v error -y -i video.mp4 -i ../aud/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -b:v 900k -pass 2 -passlogfile p2 -c:a aac -b:a 128k -ar 48000 -shortest -movflags +faststart final.mp4
ls -la final.mp4
