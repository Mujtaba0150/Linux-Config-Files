import os
import json
import subprocess
import urllib.request
import threading
import argparse

from gi import require_version
require_version("Notify", "0.7")
require_version("Gtk", "3.0")

from gi.repository import Notify, Gtk, GLib


downloadDir = os.path.expanduser("~/Downloads")


def downloadAttachment(url, name):
    path = os.path.join(downloadDir, name)
    urllib.request.urlretrieve(url, path)
    print(f"Downloaded: {path}")


def downloadActionCallback(notification, action, attachment):
    print("Download action triggered")
    if attachment and "url" in attachment:
        downloadAttachment(
            attachment["url"],
            attachment.get("name", "file")
        )


activeNotifications = []


def showNotification(data):
    title = data.get("title", "No title")
    message = data.get("message", "")
    attachment = data.get("attachment")

    notification = Notify.Notification.new(title, message)

    if attachment and "url" in attachment:
        notification.add_action(
            "download",
            "Download Attachment",
            downloadActionCallback,
            attachment
        )

    activeNotifications.append(notification)
    notification.show()
    return False


def ntfyListener(topic):
    proc = subprocess.Popen(
        ["/usr/bin/ntfy", "sub", topic],
        stdout=subprocess.PIPE,
        text=True
    )

    for line in proc.stdout:
        try:
            data = json.loads(line.strip())
        except:
            continue

        GLib.idle_add(showNotification, data)


def parseArgs():
    parser = argparse.ArgumentParser(description="ntfy GTK notification handler")
    parser.add_argument("-t", "--topic", help="ntfy topic to subscribe to")
    return parser.parse_args()


def main():
    args = parseArgs()

    Notify.init("ntfy")

    threading.Thread(
        target=ntfyListener,
        args=(args.topic,),
        daemon=True
    ).start()

    Gtk.main()


if __name__ == "__main__":
    main()