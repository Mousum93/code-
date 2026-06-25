 ## Prime Number 
def prime(num):
    temp = num
    rev = 0 

    while num > 0:
        dig = num % 10 
        rev = rev*10+dig 
        num = num//10 
    
    if temp == rev:
        print("palindrom")
    else:
        print("not palindrom")
num = int(input("Enter n here__"))
print(prime(num))