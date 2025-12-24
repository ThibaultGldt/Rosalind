#!/bin/python3

with open("PythonVillage/Working_with_files/rosalind_ini5.txt") as f:
    lines = f.readlines()
    for i in range(1, len(lines), 2):
        print(lines[i])
