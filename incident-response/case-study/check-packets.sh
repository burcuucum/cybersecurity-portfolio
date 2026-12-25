#!/bin/sh
set -eu
cd "$(dirname "$0")"
bin=${TSHARK:-/Applications/Wireshark.app/Contents/MacOS/tshark}
"$bin" -n -r evidence/synthetic-packets.pcap -T fields -E header=y -E separator=, -e frame.number -e frame.time_relative -e dns.qry.name -e dns.a -e tcp.flags -e tcp.len
