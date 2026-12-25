#!/bin/sh
set -eu
tshark_bin=${TSHARK:-/Applications/Wireshark.app/Contents/MacOS/tshark}
"$tshark_bin" -n -r "$1" -Y 'icmp.type == 8 || icmp.type == 0' -T fields -E header=y -E separator=, -e frame.number -e frame.time_epoch -e icmp.type -e icmp.seq -e frame.len -e icmp.resptime
