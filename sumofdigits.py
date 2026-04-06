def sumofdigit(num):
    sum = 0
    while num!=0:
        last_digit = num % 10
        sum +=  last_digit
        num //= 10
    return sum

def sumofdigitrec(num):
    if num == 0:
        return 0
    return num% 10 +  sumofdigitrec(num//10)

print(sumofdigit(12345))
print(sumofdigitrec(12345))