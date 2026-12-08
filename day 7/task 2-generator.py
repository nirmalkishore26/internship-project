
def find_lines(filename, keyword):
    with open(filename, "r") as file:
        for line in file:
            if keyword in line:
                yield line.strip()


for result in find_lines("day 7/sample.txt", "Python"):
    print(result)
