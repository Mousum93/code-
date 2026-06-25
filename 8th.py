## Reverse String 
def re(n):
    rev = ""
    for i in n:
        rev = i+rev
    return rev 
print(re("Python"))