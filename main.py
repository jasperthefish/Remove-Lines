# Remove lines of a file starting with prefix - Coding and store the contents in a new file.

file = open("codingal.txt", "r")
file_w = open("codingal2.txt", "w")

for n in file:
    if "Coding " in n:
        file_w.write(n)

