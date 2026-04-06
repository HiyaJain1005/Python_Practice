def findsum(num):
    sum = 0
    iLoop = 0
    
    for iLoop in range (num+1):
        sum = sum + iLoop
    return sum

def findsumrec(num):
    if num == 1:
        return 1
    return (num + findsumrec(num -1))

print(findsum(5))
print(findsumrec(5))