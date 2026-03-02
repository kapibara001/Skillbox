# По другому - "сортировка выбором"
def findMaxUnderBoundary(*args):
    currentMaxValue = float("-inf")
    
    for i in args:
        if currentMaxValue < i:
            currentMaxValue = i

    return currentMaxValue


def findTopDigits(digitCount, *digitArray):
    maxValuesArray = []
    tempArray = list(digitArray)

    for _ in range(digitCount):
        if not tempArray:
            break

        maxVal = findMaxUnderBoundary(*tempArray)
        maxValuesArray.append(maxVal)
        tempArray.remove(maxVal)

    return maxValuesArray


print(findTopDigits(3, 15, 22, 41, 77, 25))