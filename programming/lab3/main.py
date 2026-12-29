a = int(input())
b = int(input())
s = False

while True:
    try:
        c = int(input())
        
        if (a + b + c) % 7 == 0:
            s = True
            break   
        a, b = b, c   
    except EOFError:
        break

print("YES" if s else "NO")