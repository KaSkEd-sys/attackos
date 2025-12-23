#               /$$     /$$                         /$$                          
#            | $$    | $$                        | $$                          
#  /$$$$$$  /$$$$$$ /$$$$$$    /$$$$$$   /$$$$$$$| $$   /$$  /$$$$$$   /$$$$$$$
# |____  $$|_  $$_/|_  $$_/   |____  $$ /$$_____/| $$  /$$/ /$$__  $$ /$$_____/
#  /$$$$$$$  | $$    | $$      /$$$$$$$| $$      | $$$$$$/ | $$  \ $$|  $$$$$$ 
# /$$__  $$  | $$ /$$| $$ /$$ /$$__  $$| $$      | $$_  $$ | $$  | $$ \____  $$
#|  $$$$$$$  |  $$$$/|  $$$$/|  $$$$$$$|  $$$$$$$| $$ \  $$|  $$$$$$/ /$$$$$$$/
# \_______/   \___/   \___/   \_______/ \_______/|__/  \__/ \______/ |_______/  core
import os

counter = 4

def check():
    file_counter = 0
    
    if os.path.isdir("apps"):
        file_counter += 1
    
    if os.path.isfile("core.py"):
        file_counter += 1
    
    if os.path.isdir("commands"):
        file_counter += 1

    if os.path.isfile("__init__.py"):
        file_counter += 1

    if file_counter == counter:
        print("\n[YES] Successfully checked all files")
    else:
        error_counter = counter - file_counter
        print(f"\n[NO] the system has missing files ({error_counter})")

check()