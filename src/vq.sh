for v in $@; do cd /root/$v; [ -f VDONE ] && continue; python3 voice.py > voice.log 2>&1; python3 slow.py > /dev/null 2>&1; python3 words.py > words.log 2>&1; touch VDONE; done
