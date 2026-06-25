## Palindrome Number

def palin(n):
    temp = n 
    rev = 0 

    while n>0:
        dig = n%10
        rev = rev*10+dig
        n = n//10

    if temp == rev:
        print("palindrom")
    else:
        print("Notpalindrom")
n =int(input("Enter num here__"))
print(palin(n))