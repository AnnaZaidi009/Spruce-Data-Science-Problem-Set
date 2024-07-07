# Spruce Data Science Problem Set
# Question 3

def unique_elements(lst):
    unique_list = []

    #list comprehension to include those elements that are not in list.
    unique_list = [x for x in lst if x not in unique_list and not unique_list.append(x)]
    return unique_list 

print(unique_elements([4, 2, 3, 2, 1, 4, 5, 4]))
