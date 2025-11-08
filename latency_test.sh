#!/bin/bash
# latency_test.sh
OUTFILE="latency.out"
echo "Starting latency tests..." > $OUTFILE
calc_avg_rtt() {
    host1=$1
    host2=$2
    label=$3

    echo "Testing $label path: $host1 <-> $host2"
    rtt=$(sudo mnexec -a $(pgrep -f "mininet:$host1") ping -c 20 $4 | grep 'rtt min' | awk -F'/' '{print $5}')
    echo "<$host1>--<$host2>:<Average RTT = ${rtt} ms>" >> $OUTFILE
}

calc_avg_rtt h00 h40 "Red" 10.0.1.2
calc_avg_rtt h00 h50 "Green" 10.0.2.3
calc_avg_rtt h20 h30 "Blue" 10.0.3.2
calc_avg_rtt h60 h61 "Purple" 10.0.4.2
calc_avg_rtt h60 h70 "Black" 10.0.5.2

echo "All latency results saved to $OUTFILE."
