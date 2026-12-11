num=int(input("ENTER A NUMBER"))
for i in range(2,num+1):
    if num%i == 0:
        print(i)
        break
if num==i:
    print(i,"is a prime number")
else:
    print(i,"is not a prime number")