arr = [11,44,77,88,55,22,33,66,99]
element = 55

def linearSearch(arr, element):

    for i in  range(len(arr)):
        if arr[i] == element:
            return i
    return -1


result = linearSearch(arr ,element)
print(f"The Element {element} is found at index = {result}")