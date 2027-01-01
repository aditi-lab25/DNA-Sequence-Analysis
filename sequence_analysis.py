filename = input("Enter FASTA filename: ")
file = open(filename, "r")

dna = ""

for line in file:

    if line.startswith(">"):
        continue

    dna = dna + line.strip()

file.close()
a = 0
t = 0
g = 0
c = 0

for base in dna:
        if base == "A":
            a = a + 1

        elif base == "T":
         t = t + 1

        elif base == "G":
         g = g + 1

        elif base == "C":
         c = c + 1

total = len(dna)

gc = g + c
gc_percent = (gc / total) * 100

print("Total length:", total)
print("A:", a)
print("T:", t)
print("G:", g)
print("C:", c)
print("GC content:", round(gc_percent, 2), "%")
result = open("results.txt", "w")

result.write("DNA SEQUENCE ANALYSIS\n")
result.write("---------------------\n")
result.write("File: " + filename + "\n")
result.write("Total length: " + str(total) + "\n")
result.write("A: " + str(a) + "\n")
result.write("T: " + str(t) + "\n")
result.write("G: " + str(g) + "\n")
result.write("C: " + str(c) + "\n")
result.write("GC content: " + str(round(gc_percent, 2)) + "%\n")

result.close()