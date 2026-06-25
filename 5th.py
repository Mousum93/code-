## Sum of Digits 

def sum(n):
    so = 0 

    while n>0:
        dig = n%10 
        so+= dig 
        n = n // 10
    return so 
n = int(input("Enter n here__"))
print(sum(n))