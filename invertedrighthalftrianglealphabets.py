n=5
for i in range(0,n):
    sum=65
    for j in range(n-i):
        print(chr(sum),end=" ")
        sum=sum+1
    print()