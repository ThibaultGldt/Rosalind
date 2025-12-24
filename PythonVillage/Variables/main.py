#!/bin/python3
with open("PythonVillage/Variables/rosalind_ini2.txt") as f:
    a, b = f.readline().split(" ")

    print(int(a) ** 2 + int(b) ** 2)
