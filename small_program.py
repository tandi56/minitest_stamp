def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def generate_foobar():
    result = []
    for i in range(100, 0, -1):
        if is_prime(i):
            continue 
        
        if i % 3 == 0 and i % 5 == 0:
            result.append("FooBar")
        elif i % 3 == 0:
            result.append("Foo")
        elif i % 5 == 0:
            result.append("Bar")
        else:
            result.append(str(i))
            
    print(", ".join(result))

if __name__ == "__main__":
    generate_foobar()