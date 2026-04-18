import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Gdk", "4.0")

from gi.repository import Nautilus, GObject, Gdk

import os
from platform import system


class CopyPathExtension(GObject.GObject, Nautilus.MenuProvider):

    def __init__(self):
        self.clipboard = Gdk.Display.get_default().get_clipboard()

    from gi.repository import Gdk, GdkPixbuf, GLib


    def __copy_to_clipboard(self, text):
        if not text:
            return
    
        clipboard = Gdk.Display.get_default().get_clipboard()
    
        content = Gdk.ContentProvider.new_for_value(text)
    
        clipboard.set_content(content)

    def __get_paths(self, files):
        paths = []
        for f in files:
            try:
                paths.append(f.get_location().get_path())
            except Exception:
                pass
        return paths

    # -------------------------
    # FILES MENU (RIGHT CLICK FILE)
    # -------------------------
    def get_file_items(self, files):
        item = Nautilus.MenuItem(
            name="PathUtils.CopyPath",
            label="Copy Path",
            tip="Copy file path"
        )

        def on_activate(menu, selected_files):
            print("COPY FILES TRIGGERED")

            paths = self.__get_paths(selected_files)
            if not paths:
                return

            text = "\n".join(paths)
            self.__copy_to_clipboard(text)

        item.connect("activate", on_activate, files)
        return [item]

    # -------------------------
    # BACKGROUND MENU (RIGHT CLICK EMPTY SPACE)
    # -------------------------
    def get_background_items(self, current_folder):
        item = Nautilus.MenuItem(
            name="PathUtils.CopyDirPath",
            label="Copy Directory Path",
            tip="Copy current folder path"
        )

        def on_activate(menu, folder):
            try:
                path = folder.get_location().get_path()
            except Exception:
                return

            print("COPY DIR TRIGGERED")
            self.__copy_to_clipboard(path)

        item.connect("activate", on_activate, current_folder)
        return [item]