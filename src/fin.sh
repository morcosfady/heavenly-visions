# bash fin.sh v NAME.mp4  : full build of one lesson (after stills are approved)
v=$1; N=$2; cd /root/$v; rm -f FIN NLOK; python3 render.py stills 1 >/dev/null && python3 /root/k4/music.py $v > mus.log 2>&1 && python3 mix.py > mix.log 2>&1 || { echo FAIL $v; tail -n 4 mix.log; exit 1; }
T=$(python3 -c "import json;t=json.load(open('build/timeline.json'));f=30;print(int(t['total']*f/2))"); MID=$((T/300*300)); python3 /root/k4/enc.py $v $N $MID; rm -f build/seg_*.mp4
python3 render.py video 0 $MID > r1.log 2>&1 & python3 render.py video $MID 99999 > r2.log 2>&1; wait; ls build/seg_*.mp4; bash enc.sh > enc.log 2>&1; bash /root/g1/pk.sh $v >> enc.log 2>&1; ls -la $N FIN
