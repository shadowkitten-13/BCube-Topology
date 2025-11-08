#!/bin/bash
# iperf_test.sh

OUTFILE="iperf.out"
echo "# Iperf Test Output" > $OUTFILE
calc_bandwidth() {
    host1=$1
    host2=$2
    label=$3
    server_ip=$4

    echo "Testing $label path: $host1 <-> $host2"
    # Start iperf server on host2
    sudo mnexec -a $(pgrep -f "mininet:$host2") iperf -s -u > /dev/null 2>&1 &
    SERVER_PID=$!
    sleep 1
    bandwidth=$(sudo mnexec -a $(pgrep -f "mininet:$host1") iperf -c $server_ip -u -b 10M -t 10 | grep -oP '\d+\.?\d* Mbits/sec' | tail -1)
    sudo kill $SERVER_PID 2>/dev/null
    
    echo "<$host1>--<$host2>:<$bandwidth>" >> $OUTFILE
}

calc_bandwidth h00 h40 "Red" 10.0.1.2
calc_bandwidth h00 h50 "Green" 10.0.2.3
calc_bandwidth h20 h30 "Blue" 10.0.3.2
calc_bandwidth h60 h61 "Purple" 10.0.4.2
calc_bandwidth h60 h70 "Black" 10.0.5.2

echo "All iperf results saved to $OUTFILE."
