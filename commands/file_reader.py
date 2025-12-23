import os

def read(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    print(content)