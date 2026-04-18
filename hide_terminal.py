from gi.repository import Nautilus, GObject

class HideOpenInConsole(GObject.Object, Nautilus.MenuProvider):
    def __init__(self):
        pass

    def get_background_items(self, *args):
        # We return nothing to ensure we aren't adding more clutter
        return []

    def get_file_items(self, *args):
        return []