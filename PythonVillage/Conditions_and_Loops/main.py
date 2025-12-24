#!/bin/python3
with open("PythonVillage/Conditions_and_Loops/rosalind_ini4.txt") as f:
    a, b = list(map(int, f.readline().split(" ")))
    sum = 0

    for i in range(a, b):
        if i % 2 > 0:
            sum += i

    print(sum)
