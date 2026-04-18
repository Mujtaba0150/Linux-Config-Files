#!/bin/bash

while true
do
    # Check for active GSConnect SFTP mounts and extract IP and port
    gioMounts=$(gio mount -l | grep -i sftp | grep -oP 'sftp://(?:[^@]+@)?\K[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+:[0-9]+')

    if [[ -z "$gioMounts" ]]; then
        echo "No SFTP mounts found."
    else
        # Loop over each SFTP mount
        echo "$gioMounts" | while read -r ipPort; do
            ip=${ipPort%:*}    # Extract IP
            port=${ipPort#*:}  # Extract port

            echo "Found SFTP mount at IP: $ip, Port: $port"

            # Unmount the GIO mount
            echo "Unmounting $ipPort..."
            gio mount -u "sftp://$ipPort"

            # Create mount directories if they don't exist
            mkdir -p "$HOME/Documents/Phone Storage/Internal Storage" "$HOME/Documents/Phone Storage/SD Card"

            # Mount internal storage
            echo "Mounting internal storage..."
            sshfs -p "$port" kdeconnect@"$ip":/storage/emulated/0 \
                -o ssh_command="ssh -i $HOME/.config/gsconnect/private.pem -o IdentitiesOnly=yes -o PubkeyAcceptedKeyTypes=+ssh-rsa" \
                -f "$HOME/Documents/Phone Storage/Internal Storage" &

            # Mount SD card
            echo "Mounting SD card..."
            sshfs -p "$port" kdeconnect@"$ip":/storage/0099-0600 \
                -o ssh_command="ssh -i $HOME/.config/gsconnect/private.pem -o IdentitiesOnly=yes -o PubkeyAcceptedKeyTypes=+ssh-rsa" \
                -f "$HOME/Documents/Phone Storage/SD Card" &
        done
    fi

    sleep 10
done
