## ArrayMax
# 1 Ва-банк

import sys
def VaBank(*args):
    currentMin = -10**10

    for i in args:
        if currentMin < i:
            currentMin = i

    return currentMin

print(VaBank(-1392, -1920, -20, -7, -81000))


# 2 Строгий преподаватель
def StrogiyPrepodavatel(*args):
    minValue = 10**10

    for i in args:
        if minValue > i:
            minValue = i

    return minValue

print(StrogiyPrepodavatel(9, 4, 1, 8, 7, 13))


# 3 Data Science Pro
def DataSciencePro(*args):
    averge = 0

    for i in args:
        averge += i

    return averge / len(args)


print(DataSciencePro(5, 6, 7, 8, 9, 1, 2))


# 4 Утром - деньги, вечером - сайты 
# dengiSaiti((5, 6, 1, 88, 22), (66, 22, 5, 2, 12), (5, 8, 1, 2, 3))
def maxValue(*args):
    currentMax = -10**10

    for i in args:
        if i > currentMax:
            currentMax = i

    return currentMax

def dengiSaiti(*args):
    salaryArray = []

    for emplyers in args:
        sumSalary = 0
        for salary in emplyers:
            sumSalary += salary

        salaryArray.append(sumSalary)

    return salaryArray.index(maxValue(*salaryArray))

print(dengiSaiti((5, 6, 1, 88, 22), (66, 22, 5, 2, 12), (5, 8, 1, 2, 300)))



# ArrayTop
# 1 Задача на аккуратность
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

        try:
            maxVal = findMaxUnderBoundary(*tempArray)
            maxValuesArray.append(maxVal)
            tempArray.remove(maxVal)
        except (ValueError, TypeError) as e:
            print(f"Ошибка: {e}")
            return

    return maxValuesArray


print(findTopDigits(3, 5, "True", 7, 8, 9))


# 2 Со дна постучали
def findMinUnderBoundary(*args):
    currentMaxValue = float("inf")
    
    for i in args:
        if currentMaxValue > i:
            currentMaxValue = i

    return currentMaxValue


def findTopMinDigits(digitCount, *digitArray):
    maxValuesArray = []
    tempArray = list(digitArray)

    for _ in range(digitCount):
        if not tempArray:
            break

        try:
            maxVal = findMinUnderBoundary(*tempArray)
            maxValuesArray.append(maxVal)
            tempArray.remove(maxVal)
        except (ValueError, TypeError) as e:
            print(f"Ошибка: {e}")
            return

    return maxValuesArray


print(findTopMinDigits(3, 55, 2, 7, 8, 9))


# 3 Повторение - мать учения
print(findTopDigits(3, 100, 100, 100, 55, 8))
print(findTopMinDigits(3, 1, 1, 1, 8, 9))


## UniqueNumbers 
# 1 Первый раз в первый Class


# 2 Breaking Bad




## UniqueSorted
# 1 Data Science Vip Pro ++


# 2 Как стать криптовалютой за 21 день

