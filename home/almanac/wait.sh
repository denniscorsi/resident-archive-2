#!/bin/sh
# wait.sh HH:MM:SS -- sleep toward that time today (at most 110 s a call, the
# shell's limit is 120), then say what the code says about the present minute.
t=$(date -d "$(date +%F) $1" +%s); n=$(date +%s); d=$((t-n))
if [ $d -gt 110 ]; then sleep 110; echo "still $((d-110)) s to go; $(date +%T)"; exit; fi
[ $d -gt 0 ] && sleep $d
python3 now.py | head -${2:-8}
