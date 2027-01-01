# one job at a time: finished picture jobs (todo) first, then the next voice
cd /root/g1; touch todo
[ -n "$1" ] && { while pgrep -f "python3 voice.py" >/dev/null; do sleep 1; done; cd /root/$1; python3 slow.py >/dev/null 2>&1; python3 words.py > words.log 2>&1; touch VDONE; cd /root/g1; }
while true; do
  L=$(head -n1 todo); if [ -n "$L" ]; then sed -i 1d todo; echo "$(date +%H:%M) build $L"; bash fin.sh $L; continue; fi
  V=""; for v in $(cat voices); do [ -f /root/$v/VDONE ] || { V=$v; break; }; done
  if [ -n "$V" ]; then echo "$(date +%H:%M) voice $V"; bash vq.sh $V; else sleep 5; fi
done
