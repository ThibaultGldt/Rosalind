#!/bin/python3

with open("PythonVillage/Dictionnaries/rosalind_ini6.txt") as f:
    words = f.readline().strip("\n").split(" ")
    dict = {}

    for i in words:
        if i in dict:
            dict[i] += 1
        else:
            dict[i] = 1

    for j in dict:
        print(j + " " + str(dict[j]))
