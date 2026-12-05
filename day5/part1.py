def get_buttons():
    with open("input.txt", "r") as file:
        contents = file.read()
        buttons = contents.replace("[", "").replace("]", "").split()
        return buttons


# brute force way:
# implement each button as a function
# the run all combinations of three?
# O(n^3), seems reasonable enough since n is so small (9)

# am i missing something above 
# can it be done faster
# yes, dp?
# from 0, what numbers can you get to with 1 button press.
# then from those numbers, what can you get ot with 1 more
# repeat a third time
# faster than brute because there a potentially a lot of intersections 
# just cache as you go 

# can it be done better than that
# does the order of the operations matter?
# mult and div should be swappable
# bksp is just /10, also cancels a number operation before it
# need to figure out oct
# -> is easy, but not like anyting else i dont think

# i think n is small enough where it can just be brute forced with some caching
# we will see what the second part is

# parsing will be a little annoying, maybe need to learn python pattern matching

def number(input, number):
    return int(str(input) + str(number))

def mult(input, multiplier):
    return input * multiplier

def div(input, divisor):
    return input // divisor

def bksp(input):
    res = str(input)[:-1]
    return int(res) if res != "" else 0

def arrow(input, frm, to):
    return int(str(input).replace(str(frm), str(to)))

def oct(input):
    if input < 8:
        return input

    pow = 0
    while 8 ** pow <= input:
        pow += 1
    pow -= 1
    output = input // 8 ** pow
    remainder = input % 8 ** pow
    return int(str(output) + str(oct(remainder)))

def parse_button(button):
    # not gonna bother handling bad buttons since those shouldnt exist
    if len(button) == 1:
        return lambda input: number(input, int(button)) 
    elif button[0] == "*":
        return lambda input: mult(input, int(button[1]))
    elif button[0] == "/":
        return lambda input: div(input, int(button[1]))
    elif button == "bksp":
        return bksp
    elif button == "oct":
        return oct
    else:
        return lambda input: arrow(input, int(button[0]), int(button[-1]))


buttons = get_buttons()

nums_after_one = set()
for button in buttons:
    nums_after_one.add(parse_button(button)(0))

nums_after_two = set()
for n in list(nums_after_one):
    for button in buttons:
        nums_after_two.add(parse_button(button)(n))

nums_after_three = set()
for n in list(nums_after_two):
    for button in buttons:
        nums_after_three.add(parse_button(button)(n))

all_nums = nums_after_one.union(nums_after_two).union(nums_after_three)
print(sum(list(all_nums)))

# too high: 20415