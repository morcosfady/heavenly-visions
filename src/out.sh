# out.sh g11 1.1S : copy finished video + thumbnail to outputs
O="/mnt/user-data/outputs/Grade 1/Lesson $2"; mkdir -p "$O"; cp /root/$1/G1*.mp4 "$O/"; cp /root/$1/th/Thumbnail_1.jpg "$O/Thumbnail $2.jpg"; ls "$O"
