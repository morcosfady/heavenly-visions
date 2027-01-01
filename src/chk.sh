# chk.sh g12 : finished video check
for v in $@; do cd /root/$v; f=$(ls G1*.mp4); ffmpeg -y -loglevel error -i "$f" -vf "fps=1/5,scale=300:-1,tile=8x5" -frames:v 1 -q:v 5 chk/full.jpg; echo "$v $(ffprobe -v error -show_entries format=duration,bit_rate -of csv=p=0 "$f") $(ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 | tr '\n' ' ')"; done
