max_val = 1000000000

def pairClosest(a,n,x):
    res_l,res_r = 0,0 

    l,r,diff = 0,n-1,max_val
    #0,4,1....

    while r>l:

        if abs(a[l]+a[r]-x)<diff:
            res_l = l
            res_r = r
            print(l,r)
            diff = abs(a[l]+a[r]-x)

        if a[l]+a[r] > x:
            r-=1
            print(l,r)

        else:
            l+=1
            print(l,r)
    print('The closest pair to sum {} is {} and {}'.format(x,a[res_l],a[res_r])) 

a = [10,22,20,29,30,40]
n = len(a)
x = 54
pairClosest(a,n,x)
