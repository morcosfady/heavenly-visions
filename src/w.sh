# wait up to 590 s for the next event
L=/root/g1/master.log; n=$(grep -c "voice\|build " $L); for i in $(seq 1 117); do sleep 5; [ $(grep -c "voice\|build " $L) != $n ] && break; done
grep -v "^-rw\|^build" $L | tail -3 | cut -c1-90; V=$(grep voice $L | tail -1 | awk '{print $3}'); echo "raw $V: $(ls /root/$V/voice/raw* 2>/dev/null | wc -l)/14  todo: $(cat /root/g1/todo | tr '\n' ' ') $(date +%H:%M)"
