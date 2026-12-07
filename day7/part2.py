from collections import defaultdict
from collections import deque

def get_instructions():
    with open("input.txt", "r") as file:
        instructions = file.read().replace(",", " ").split('\n')
        return instructions

# example:
# A is between B and C
# D is between E and F
# B is +0,-0 from E
# C is +0,-0 from F
# D is at 123,456

def mult(node, num):
    res_node = defaultdict(int)
    for key in node.keys():
        total = num * node[key]
        if key != "const" and total == 0:
            continue
        res_node[key] = total
    return res_node

def add(node1, node2):
    res_node = defaultdict(int)
    for key in set(node1.keys()).union(set(node2.keys())):
        total = node1[key] + node2[key]
        if key != "const" and total == 0:
            continue
        res_node[key] = total
    return res_node

instructions = get_instructions()
known_nodes = {}
equations = []

for instruction in instructions:
    match instruction.split():
        case [A, "is", "at", x, y]:
            known_nodes[f"{A}x"] = defaultdict(int, {"const": int(x)})
            known_nodes[f"{A}y"] = defaultdict(int, {"const": int(y)})
        case [A, "is", xtrans, ytrans, "from", B]:
            equations.append({"coefs": {f"{A}x": 1, f"{B}x": -1}, "rhs": int(xtrans)})
            equations.append({"coefs": {f"{A}y": 1, f"{B}y": -1}, "rhs": int(ytrans)})
        case [A, "is", "between", B, "and", C]:
            equations.append({"coefs": {f"{A}x": 2, f"{B}x": -1, f"{C}x": -1}, "rhs": 0})
            equations.append({"coefs": {f"{A}y": 2, f"{B}y": -1, f"{C}y": -1}, "rhs": 0})


def is_resolved(node):
    if node not in known_nodes.keys():
        return False
    keys = list(known_nodes[node].keys())
    return len(keys) == 1 and keys[0] == "const"


queue = deque([node for node in known_nodes.keys()])
t = 1
while not is_resolved("Xx") or not is_resolved("Xy"):
    # Resolve everything that can be fully known
    while queue:
        node = queue.popleft()
        for equation in equations:
            if node not in equation["coefs"].keys():
                continue # this equation is not relevant

            unknown_nodes_eq = [n for n in equation["coefs"].keys() if n not in known_nodes.keys()]
            known_nodes_eq = [n for n in equation["coefs"].keys() if n in known_nodes.keys()]

            if len(unknown_nodes_eq) == 1:
                # resolve the missing variable
            
                missing_node_value = defaultdict(int, {"const": equation["rhs"]})
                for node2 in known_nodes_eq:
                    node2_mult = mult(known_nodes[node2], -equation["coefs"][node2])
                    missing_node_value = add(missing_node_value, node2_mult)
                missing_node_value = mult(missing_node_value, 1/equation["coefs"][unknown_nodes_eq[0]])

                known_nodes[unknown_nodes_eq[0]] = missing_node_value
                queue.append(unknown_nodes_eq[0])

            elif len(unknown_nodes_eq) == 0:
                # resolve a temp variable, if any
                resolved_value = defaultdict(int, {"const": -equation["rhs"]})
                for node2, coef in equation["coefs"].items():
                    node2_mult = mult(known_nodes[node2], coef)
                    resolved_value = add(resolved_value, node2_mult)

                # check if resolve value has an temp vars
                temp_vars = [key for key in resolved_value.keys() if "temp" in key and resolved_value[key] != 0]
                if len(temp_vars) == 0:
                    continue

                # there is a temp var, we can resolve it
                temp_var = temp_vars[0]
                temp_coef = resolved_value[temp_var]
                replacement = defaultdict(int)
                for k, v in resolved_value.items():
                    if k != temp_var:
                        replacement[k] = -v / temp_coef

                # replace the temp var with the replacement in all nodes that contain it
                for node2 in known_nodes.keys():
                    if temp_vars[0] in known_nodes[node2].keys():
                        temp_coef = known_nodes[node2].pop(temp_vars[0])
                        known_nodes[node2] = add(known_nodes[node2], mult(replacement, temp_coef))

    # Randomly pick an unknown node and assign it some temporary value t
    for equation in equations:
        unknown_nodes_eq = [n for n in equation["coefs"].keys() if n not in known_nodes.keys()]
        if len(unknown_nodes_eq) > 1:
            choices = [u for u in unknown_nodes_eq if u not in ("Xx", "Xy")]
            if not choices:
                continue
            unknown_node = choices[0]
            known_nodes[unknown_node] = defaultdict(int, {f"temp{t}": 1})
            queue.append(unknown_node)
            t += 1
            break

print(int(known_nodes["Xx"]["const"]), int(known_nodes["Xy"]["const"]))