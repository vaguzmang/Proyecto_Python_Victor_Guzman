from auth import login
from menus.menu_main import show_main_menu

def main():
    user = login()
    show_main_menu(user)
