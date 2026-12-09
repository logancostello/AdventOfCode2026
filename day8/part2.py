import math

def get_input():
    with open("input.txt", "r") as file:
        lines = file.read().split("\n")
        seed = lines[0].split()[1]
        start = int(lines[1].split()[2])
        length = int(lines[2].split()[2])
        return seed, start, length

# seed, start, length = get_input()
# start += 100000000000000

# string = seed
# n = 1
# while len(string) < start + length - 1:
#     print(len(string))
#     for i in range(n+n-2, n-2, -1):
#         string += string[i]
#     n+=1

# print(string[start-1:start+length-1])


# problems with brute force:
# takes forever and memory

# can it be defined recursively???
# so you can skip a bunch of the calculations

# abcde
# abcdea
# abcdeacb
#        ^ pos 8, came from pos 2
#       ^ pos 7 came from pos 3
#      ^ pos 6 came from pos 1

# you have to know the length of the string at the time you placed it
# actualy the length is just based on the the position
# lengths:
# 5, 6, 8, 11, 15, 20, ...
# subtract off the initial length
# 0, 1, 3, 6, 10, 15
# 0, 1, 2, 3,  4,  5
# get n from the length: SUM = n(n+1) / 2
# so n^2 + n - 2S = 0
# quadratic equation: n = (-1 + sqrt(1 + 8S)) / 2
# ok so that will work on the end position of each state, but what about all the other
# n will be not be an integer, but it should be between the high and low bounds (check this)
# can round it up, then based on the length for the rounded n, you could figure out how many away you are?
# then theres gonna be some weird subtracting from the bounds to get the reverse, but that shouldn't be awful
# right ...

# probably could memoize, but probably not needed. oh well

seed, start, length = get_input()
start += 100000000000000


def get_n(idx):
    l = idx - len(seed)
    return (-1 + math.sqrt(1 + 8*l)) / 2

def get_idx(n):
    return ((n * (n + 1)) / 2) + len(seed)


def get_char_at_idx(idx):
    if idx <= len(seed):
        return seed[int(idx-1)]

    n = get_n(idx)
    if n % 1 == 0:
        return get_char_at_idx(int(n))

    rounded_n = math.ceil(n)
    rounded_idx = get_idx(rounded_n)
    diff = rounded_idx - idx

    return get_char_at_idx(rounded_n + diff)

string = ""
for idx in range(start, start+length):
    string += get_char_at_idx(idx)

print(string)