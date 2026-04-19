#codigo com for

for c in range(1,11):
    if c == 7:
        continue
    print(c)
    
    
#codigo com while e break

c = 1
while True:
    if c == 7:
        c+=1
        continue
    if c == 11:
        break
    print(c)
    c+=1