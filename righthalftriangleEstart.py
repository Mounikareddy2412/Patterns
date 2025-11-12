n=5
for i in range(0,n):
    for j in range(0,i+1):
        print(chr(sum),end="")
        sum=sum+i
    sum=sum-1
    print()
