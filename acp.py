max = 1000000000


def nearest_sum(a,n,x):
    res_l,res_r = 0,0

    l,r,diff = 0,n-1,max

    while(r>l):
        if abs(a[l]+a[r]-x)<diff:
            res_l = l
            res_r = r
            diff = abs(a[l]+a[r]-x)

        if a[r]+a[l] > x:
            r-=1
        else:
            l+=1
    print('The closest pair of sum {} is {} and {}'.format(x,a[res_l],a[res_r]))

a = [2,14,29,43]
n =len(a)
x = 32
nearest_sum(a,n,x)            

