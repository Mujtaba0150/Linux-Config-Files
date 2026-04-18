import gi
import sys

gi.require_version('GObject', '2.0')

from gi.repository import Nautilus, GObject

import subprocess
import shutil
import urllib.parse
import time
import re
import os


def substitute_name(file_name):
    """
    Replace %date[...] patterns with strftime formatted dates.
    """
    regex = r"\%date\[.*?\]"

    matches = re.finditer(regex, file_name, re.MULTILINE)

    for match in matches:
        format_str = match.group()[6:-1]
        date_str = time.strftime(format_str)
        file_name = file_name.replace(match.group(), date_str)

    return file_name


def create_unique_folder(path):
    """
    Create folder if not exists.
    """
    if not os.path.isdir(path):
        subprocess.check_call(['mkdir', '-p', path])


def create_folder(path):
    """
    Create folder, or append (1), (2), ... if exists.
    """
    if not os.path.isdir(path):
        subprocess.check_call(['mkdir', '-p', path])
        return path

    i = 1
    while True:
        new_path = f"{path}({i})"
        if not os.path.isdir(new_path):
            subprocess.check_call(['mkdir', '-p', new_path])
            return new_path
        i += 1


def copy_into_folder(source, destination):
    """
    Recursively copy template folder into destination.
    """
    for cwd, folders, files in os.walk(source):
        relative_path = os.path.relpath(cwd, source)
        dest_dir = os.path.join(destination, relative_path) if relative_path != "." else destination

        create_unique_folder(dest_dir)

        for folder in folders:
            folder_name = substitute_name(folder)
            create_unique_folder(os.path.join(dest_dir, folder_name))

        for file in files:
            src_file = os.path.join(cwd, file)
            dst_file = os.path.join(dest_dir, substitute_name(file))
            shutil.copy2(src_file, dst_file)


class NewFolderFromTemplate(GObject.GObject, Nautilus.MenuProvider):

    def __init__(self):
        super().__init__()

        config_path = os.path.expanduser("~/.config/user-dirs.dirs")

        self.template_folders_directory = os.path.expanduser("~/FolderTemplates")

        if os.path.exists(config_path):
            with open(config_path, "r") as f:
                data = f.read()

            match = re.search(r'XDG_TEMPLATES_DIR="(.*?)"', data)
            if match:
                base = match.group(1).replace("$HOME", os.environ["HOME"])
                self.template_folders_directory = os.path.join(base, "../FolderTemplates")

        create_unique_folder(self.template_folders_directory)
        create_unique_folder(os.path.join(self.template_folders_directory, "New Folder"))

    def button_clicked(self, menu, folder, current_directory):
        path = create_folder(os.path.join(current_directory, substitute_name(folder)))
        print(f"{folder} Created")
        copy_into_folder(
            os.path.join(self.template_folders_directory, folder),
            path
        )

    def get_background_items(self, current_folder):
        current_directory = urllib.parse.unquote(current_folder.get_uri()[7:])

        submenu = Nautilus.Menu()

        if os.path.isdir(self.template_folders_directory):
            for item in os.listdir(self.template_folders_directory):
                full_path = os.path.join(self.template_folders_directory, item)

                if os.path.isdir(full_path):
                    menu_item = Nautilus.MenuItem(
                        name=f'NewFolderFromTemplate::{item}',
                        label=item,
                        tip='',
                        icon=''
                    )

                    menu_item.connect(
                        "activate",
                        self.button_clicked,
                        item,
                        current_directory
                    )

                    submenu.append_item(menu_item)

        menuitem = Nautilus.MenuItem(
            name='NewFolderFromTemplate::FolderTemplates',
            label='New Folder from Template',
            tip='',
            icon=''
        )

        menuitem.set_submenu(submenu)

        return (menuitem,)