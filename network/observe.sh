#!/bin/zsh
set -eu
date -u '+Observed %FT%TZ'
vm="$HOME/Library/Containers/com.utmapp.UTM/Data/Documents/Ubuntu Cybersecurity Lab.utm/config.plist"
for key in Backend System.CPUCount System.MemorySize Network.0.Mode Network.0.IsolateFromHost; do
printf '%s ' "$key"
plutil -extract "$key" raw -o - "$vm"
done
plutil -extract Network json -o - "$vm" | node -e 'const a=JSON.parse(require("fs").readFileSync(0)); console.log("Adapters",a.length,"Forwarding rules",a.reduce((s,i)=>s+i.PortForward.length,0))'
launchctl print system/com.tenablesecurity.nessusd | grep -m1 'state ='
grep -E '^PLUGIN_(SET|FEED) =' /Library/Nessus/run/var/nessus/plugin_feed_info.inc
for app in UTM Wireshark; do
printf '%s ' "$app"
plutil -extract CFBundleShortVersionString raw -o - /Applications/$app.app/Contents/Info.plist
done
