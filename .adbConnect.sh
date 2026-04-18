#!/bin/bash
export DISPLAY=:0
export XDG_RUNTIME_DIR=/run/user/1000
export DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/1000/bus

# Wait for network
while ! ping -c 1 8.8.8.8 >/dev/null 2>&1; do sleep 10; done

sleep 10

# Try ADB connection
if adb-R8VT500HNQT-e7XXEx; then
    ~/.local/bin/ntfy send "Connected via TLS"
elif adb connect 192.168.100.24:5555; then
    ~/.local/bin/ntfy send "Connected via TCP"
else
    ~/.local/bin/ntfy send "Connection Failed"
fi
