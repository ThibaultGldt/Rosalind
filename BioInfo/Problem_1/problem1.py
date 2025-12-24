def rosalind_dna():
    with open("rosalind_dna.txt") as sequence:
            string = sequence.read()
            A = string.count('A')
            T = string.count('T')
            C = string.count('C')
            G = string.count('G')
    print(A, C, G, T, '\n')

rosalind_dna()
