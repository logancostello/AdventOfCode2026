def get_input():
    with open("input.txt", "r") as file:
        lines = file.read().split("\n")
        seed = lines[0].split()[1]
        start = int(lines[1].split()[2])
        length = int(lines[2].split()[2])
        return seed, start, length

seed, start, length = get_input()

# not 0 indexed
# example: abcde
# start: 2, length: 2
# password = bc

string = seed
n = 1
while len(string) < start + length - 1:
    for i in range(n+n-2, n-2, -1):
        string += string[i]
    n+=1

print(string[start-1:start+length-1])