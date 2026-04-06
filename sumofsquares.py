def sumofsquare(num):
    #to avoid overflow 
    #n*(n + 1)*(2 * n + 1) / 6 = (n * (n + 1) / 2) * (2 * n + 1) / 3;
    #formula for summation of squares
    return ((num*(num+1)/2)*(2*num+1)/3)

def summation(num):
    sum = 0
    for iLoop in range(1,num+1):
       sum += iLoop**2
    return sum

print(sumofsquare(10))
print(summation(10))