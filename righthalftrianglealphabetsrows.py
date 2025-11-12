n=5
sum=69
for i in range(0,n):
    for j in range(0,i+1):
        print(chr(sum),end=" ")
        sum=sum+1
    sum=sum-1
    print()