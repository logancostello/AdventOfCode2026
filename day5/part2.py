def get_buttons():
    with open("input.txt", "r") as file:
        contents = file.read()
        buttons = contents.replace("[", "").replace("]", "").split()
        return buttons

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

    highest_pow = 0
    while 8 ** highest_pow <= input:
        highest_pow += 1
    highest_pow -= 1

    result = ""
    for pow in range(highest_pow, -1, -1):
        result += str(input // 8 ** pow)
        input %= 8 ** pow

    return int(result)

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

reachable_nums = set([0])

while True:
    init_n_reachable = len(reachable_nums)

    # push buttons
    for n in list(reachable_nums):
        for button in buttons:
            resulting_num = parse_button(button)(n)
            if resulting_num <= 9999:
                reachable_nums.add(resulting_num)

    if init_n_reachable == len(reachable_nums):
        # pressing buttons did not create a new number
        break

print(sum(list(reachable_nums)))