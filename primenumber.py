import math
def isprime(num):
    if num <= 1:
        return False
    if num ==2 or num ==3:
        return True
    if num % 2 ==0 or num %3 == 0:
        return False
    iLoop = 5
    while iLoop*iLoop<= num:
        if num % iLoop == 0 or num % (iLoop +2):
            return False
        iLoop += 6
    return True

print(isprime(7))
        
    