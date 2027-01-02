# pk.sh gXX : limit audio peaks of the finished mp4 (video copied)
cd /root/$1; F=$(ls G1-*.mp4); ffmpeg -y -loglevel error -i "$F" -map 0:v -map 0:a -c:v copy -af "aresample=192000,alimiter=limit=${2:-0.80}:attack=3:release=60:level=false,aresample=48000" -c:a aac -b:a 192k -movflags +faststart t_.mp4 && mv t_.mp4 "$F"
ffmpeg -hide_banner -nostats -i "$F" -map 0:a -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
