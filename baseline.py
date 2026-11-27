import sys

filename = sys.argv[1]


def LISDC(Q): 
    # START: Write your code 

    max_list = [(0, None)]

    for i in Q:
        for j in range(len(max_list) - 1, -1, -1):
            if 2 * i > max_list[j][0]:
                maxim = max(i, max_list[j][0])
                next = j + 1

                if next == len(max_list) or maxim < max_list[next][0]:
                    node = (i, max_list[j][1])

                    if next == len(max_list):
                        max_list.append((maxim, node))
                    else:
                        max_list[next] = (maxim, node)

    nums = []
    node = max_list[-1][1]

    while node is not None:
        nums.append(node[0])
        node = node[1]

    nums.reverse()
    print(*nums)

    # END: Write your code

def processInput():
    
    with open(filename, "r") as f:
        for line in f:
            arr = [int(x) for x in line.split()]
            LISDC(arr)
            print("Printing one output for input line: ", line)

processInput()