## prints array, two elements of index i and j are in red 
def print_array(array, index1, index2):
    s = "[ "
    for i in range(len(array)):
        if i == index1 or i == index2:
            s += "\033[31m"
        s += str(array[i])
        if i == index1 or i == index2:
            s += "\033[0m"
        if i < len(array) - 1:
            s += ", "
    print(s + "]")

## tests an array if it's sorted
def is_sorted(array):
    for i in range(len(array) - 1):
        if array[i+1] < array[i]:
            return False
    return True
