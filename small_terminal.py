# ATTACK OS SMALL TERMINAL
from core import check
from commands.file_reader import read
from commands.clear import clr
def terminal():
    user = input("[fastuser] > ")
    
    if user == "fastcheck":
        check()
    
    elif user == "read":
        filename = input("fn > ")
        read(filename=filename)
    
    elif user == "exit" or user == "quit":
        print("Exiting terminal...")
        return False 
    
    elif user == "clr":
        clr()

    elif user == '':
        pass
    
    else:
        print(f"Unknown command: {user}")
    
    return True

try:
    print("FastTerminal 0.1")
    
    while True:
        if not terminal():
            break

except KeyboardInterrupt:
    print("\n\nTerminal interrupted by user")
except Exception as e:
    print(f"\nError: {e}")