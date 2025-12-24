#!/bin/python3
with open("PythonVillage/String_and_Lists/rosalind_ini3.txt") as f:
    lines = f.readlines()
    str = lines[0]
    a, b, c, d = list(map(int, lines[1].split(" ")))

    print(str[a : b + 1] + " " + str[c : d + 1])
