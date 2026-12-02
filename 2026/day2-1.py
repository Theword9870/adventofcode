# from collections import Counter

defaultstring = "roygbv"
instructions = input("Enter Instructions: ")
#p1
skip_p1 = True if input("Skip P1? (y/n): ").lower() == "y" else False
def run_inst(inst):
    currentpos = 0
    count = 0
    for char in inst:
        print(char)
        print(currentpos)
        newloc = defaultstring.find(char)
        print(newloc)
        if newloc > currentpos:
            print(f"o: >+{newloc - currentpos}")
            count += (newloc - currentpos)
        elif newloc < currentpos:
            print(f"o: <+{abs(len(defaultstring) - currentpos) + newloc}")
            count += abs(len(defaultstring) - currentpos) + newloc
        elif newloc == currentpos:
            print(f"o: =+{len(defaultstring)}")
            count += len(defaultstring)
        currentpos = newloc
        print(count)
        print("-")
    return count
print("------")

print(f"p1: {run_inst(instructions) if not skip_p1 else "n/a"}")

