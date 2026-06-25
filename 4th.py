## Count Digits

def count(n):
    cou = 0 
    while n > 0:
        cou+= 1
        n = n // 10 
    return cou 
n = int(input("Enter n here__"))
print(count(n))