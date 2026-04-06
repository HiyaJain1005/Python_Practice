#digit by digit
def reversedigit(num):
    reverse = 0 
    while (num > 0):
        digit = num % 10
        reverse = reverse*10 + digit
        num = num // 10
    return reverse

#reverse by string operation

def reversedigitbystr(num):
    digit_string = str(num)
    digit_string =  list(digit_string)
    digit_string.reverse()
    digit_string = ''.join(digit_string)
    
    final_digit = int(digit_string)
    return(final_digit)

#by slicing

def reversedigitslicing(num):
    digit_string = str(num)
    digit_string = digit_string[::-1]#reversing the string through slicing
    final_digit = int(digit_string)
    return (final_digit)

print(reversedigit(1234))
print(reversedigitbystr(1234))
print(reversedigitslicing(1234))