"""
Napisati rekurzivnu funkciju koja kao parametar prima string, a kao rezultat taj string ispisuje sa zada.
"""

def ispisi_obrnuto(s):
    if s =="":
        return
    else:
        ispisi_obrnuto(s[1:])
        print(s[0], end="")

ispisi_obrnuto("rjec")
