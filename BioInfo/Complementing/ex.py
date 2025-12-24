def complementing(s: str):
    output: str = ""
    reversed = s[::-1]
    for c in reversed:
        match c:
            case 'A':
                output = output + 'T'
            case 'T':
                output = output + 'A'
            case 'C':
                output = output + 'G'
            case 'G':
                output = output + 'C'
    return output

with open("rosalind_revc.txt") as f:
    print(complementing(f.read()))
