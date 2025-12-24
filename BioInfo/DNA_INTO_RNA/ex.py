def dna_into_rna(s):
    print(s.replace("T", "U"))

with open('rosalind_rna.txt') as f:
    dna_into_rna(f.read())
