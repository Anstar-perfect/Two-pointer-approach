def isPairSum(a,n,x):
    i=0
    j=n-1

    while(i<j):
        if (a[i]+a[j] == x):
            return [a[i],a[j]]
        
        elif (a[i]+a[j]<x):
            i+=1
        else:
            j-=1
    return 0

a = [2,3,92,109,230]
n = len(a)
x = 232

print('The pair with sum equal to {} is {}'.format(x,isPairSum(a,n,x)))
