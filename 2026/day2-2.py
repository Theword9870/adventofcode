defaultstring = "roygbv"
instructions = list(input("Enter Instructions 2: "))

def find_far(cp, pos_opts):
    opts = []
    for char in pos_opts:
        newloc = defaultstring.find(char)
        if newloc > cp:
            # print(f"o: >+{newloc - cp}")
            opts.append((char, newloc - cp))
        elif newloc < cp:
            # print(f"o: <+{abs(len(defaultstring) - cp) + newloc}")
            opts.append((char, abs(len(defaultstring) - cp) + newloc))
        elif newloc == cp:
            # print(f"o: =+{len(defaultstring)}")
            opts.append((char, len(defaultstring)))
    # opts_dict = dict(opts)
    # print(opts)
    return max(opts, key=lambda x: x[1])

current_pos = 0
count = 0
# print(find_far(current_pos,instructions))

new_opts = instructions.copy()
for char in instructions:
    # temp = instructions[x]
    far = find_far(current_pos,new_opts)
    # print(far)
    count += far[1]
    # print(count)
    # print(instructions)
    current_pos = defaultstring.index(far[0])
    new_opts.remove(far[0])
    # print(new_opts)
    # print("-")
print("---")
print(count)
    

