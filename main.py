def isPairSum(a,n,x):
    for i in range(n):
        for j in range(n):

            if(i==j):
                continue
            if (a[i]+a[j] == x):
                return[a[i],a[j]]
            
            if (a[i]+a[j]>x):
                break
    return 0

a = [1,4,5,9,23,29]
n = len(a)
x = 32

print('The pair with the sum equal to {} is {}'.format(x,isPairSum(a,n,x)))
 
 

