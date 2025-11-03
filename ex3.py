# Exercise 3:
    # Write a function flatten(list_2D) that transforms a 2D list passed as parameter into a
    # 1D list. For simplicity, the input parameter is assumed to be a valid input. For example:
        # >>> flatten([[1,2],[3,4,5,6],[7],[8,9]])
        # [1,2,3,4,5,6,7,8,9]
        # >>> flatten([[1,2],[],[7],[]])
        # [1,2,7]
        # >>> flatten([[1,2,3,4,5]])
        # [1,2,3,4,5]

def flatten(list_2D:list[list[int]]) -> list[int]:
    list_1D = []
    for l in list_2D:
        for el in l:
            list_1D.append(el)
    return list_1D