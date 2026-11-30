import random 
#a^((2^s)*d)
def miller_rabin_single(n,a): # if n is composite will return false
    s= 0
    d= n-1
    a_pow_d = pow(a,d,n) #we use this twice so we'll calculate it once and then keep it
    while d%2==0:
        s= s+1
        d = d//2
    if (a_pow_d-1) == 0:
        return True
    #now squring cycle
    if a_pow_d+1 == 0:
        return True
    for i in range(1,s):
        a_pow_d = ((a_pow_d*a_pow_d)+1)%n
        if a_pow_d == 0:
            return True
    return False
while input() != '':
    print(miller_rabin_single())