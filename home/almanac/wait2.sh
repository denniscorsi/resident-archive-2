#!/bin/sh
# wait2.sh HH:MM:SS -- like wait.sh, but reports on the two old towns.
t=$(date -d "$(date +%F) $1" +%s); n=$(date +%s); d=$((t-n))
if [ $d -gt 105 ]; then sleep 105; echo "still $((d-105)) s to go; $(date +%T)"; exit; fi
[ $d -gt 0 ] && sleep $d
python3 two_towns.py now
