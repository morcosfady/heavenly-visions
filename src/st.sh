# st.sh g11 "1:word:n:off ..."
cd /root/g1; L=$(grep -l "D\['$1'\]" l_*.py | head -1); python3 $L $1; cd /root/$1; nice -n 19 python3 /root/k4/stills.py q "$2 intro outro" 2>&1 | grep -iE "error|SKIP|total|Trace|No such|Key" ; ls -la q_1.jpg | cut -c20-80; python3 /root/g1/evchk.py $1; python3 /root/g1/klchk.py $1 | grep -E "SHORT|OVERLAP"; ls q_*
