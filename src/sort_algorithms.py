## selection sort #################################################################
def selection_sort(array):
    """sorts an array using selection sort without changing the original array"""
    print("selection sort : ")
    array_copy = array.copy()
    
    if len(array_copy) <= 1:
        return array_copy
    
    for i in range(len(array_copy) - 1):
        min_index = i
        for j in range(i + 1, len(array_copy)):
            if array_copy[j] < array_copy[min_index]:
                min_index = j
        if min_index != i:
            # print(f"Step {i}: ", end="")
            # print_array(array_copy, i, min_index)
            array_copy[i], array_copy[min_index] = array_copy[min_index], array_copy[i]
    
    return array_copy


## insertion sort #################################################################
def insertion_sort(array):
    """sorts an array using insertion sort without changing the original array"""
    print("insertion sort : ")
    array_copy = array.copy()
    if len(array_copy) <= 1:
        return array_copy
    for i in range(1, len(array_copy)):
        j = i
        while j > 0 and array_copy[j] < array_copy[j-1]:
            array_copy[j], array_copy[j-1] = array_copy[j-1], array_copy[j]

            # print(f"Step {i}: ", end="")
            # print_array(array_copy, j, j-1)
            j -= 1
    
    return array_copy

## bubble sort  ####################################################################
def bubble_sort(array):
    """sorts an array using bubble sort without changing the original array"""
    print("bubble sort : ")
    array_copy = array.copy()
    if len(array_copy) <= 1:
        return array_copy
    step = 0
    for i in range(len(array_copy) - 1):
        swapped = False
        for j in range(len(array_copy) - 1 - i):
            if array_copy[j] > array_copy[j+1]:
                array_copy[j], array_copy[j+1] = array_copy[j+1], array_copy[j]
                # print(f"Step {step}: ", end="")
                # print_array(array_copy, j, j+1)
                step += 1
                swapped = True
        if not swapped:
            break
    
    return array_copy

## merge sort ####################################################################
def merge_sort(array):
    """sorts an array using merge sort without changing the original array"""
    print("merge sort : ")
    def ms(array) :
        array_copy = array.copy()
        if len(array_copy) <= 1:
            return array_copy
        mid = len(array_copy) // 2
        left = array_copy[:mid]
        right = array_copy[mid:]
        left = ms(left)
        right = ms(right)
        return merge(left, right)
        
    return ms(array)

def merge(left, right):
    """merges two sorted arrays"""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result

## quick sort ###################################################################
def quick_sort(array):
    """sorts an array using quick sort without changing the original array"""
    print("quick sort : ")
    def qs(array) :
        array_copy = array.copy()
        if len(array_copy) <= 1:
            return array_copy
        pivot = array_copy[0]
        left = []
        right = []
        for i in range(1, len(array_copy)):
            if array_copy[i] < pivot:
                left.append(array_copy[i])
            else:
                right.append(array_copy[i])
        left = qs(left)
        right = qs(right)
        return left + [pivot] + right
    
    return qs(array)



