# Exercise 4:
    # Write a function rasterise(list_1D, width) that transforms a 1D list passed as
    # parameter into a 2D list, where each sub-list have width elements. If the length of the 1D list
    # is not a multiple of width, the function returns None. If width is less than 1, the function
    # returns None.
    # For example:
        # >>> rasterise([1,2,3,4,5,6,7,8],4)
        # [[1,2,3,4],[5,6,7,8]]
        # >>> rasterise([1,2,3,4,5,6,7,8],2)
        # [[1,2],[3,4],[5,6],[7,8]]
        # >>> rasterise([1,2,3,4,5,6,7,8],1)
        # [[1],[2],[3],[4],[5],[6],[7],[8]]
        # >>> rasterise([1,2,3,4,5,6,7,8],0)
        # None
        # >>> rasterise([1,2,3,4,5,6,7,8],3)
        # None

def rasterise(list_1D:list[int], width:int) -> list[list[int]] | None:
    if width < 1:
        return None
    
    if len(list_1D) % width != 0:
        return None
    
    list_2D = []
    subList = []

    for el in list_1D:
        if len(subList) != width:
            subList.append(el)
        else:
            list_2D.append(subList)
            subList = [el]

    list_2D.append(subList)

    return list_2D