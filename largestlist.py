def find_largest_number(lst):
    if lst:
        largest = lst[0]
        for num in lst:
            if num > largest:
                largest = num
        return largest
    else:
        return None
numbers = [3, 5, 7, 2, 8, 6]
largest_number =  find_largest_number(numbers)
print("The Largest Number is:",largest_number)