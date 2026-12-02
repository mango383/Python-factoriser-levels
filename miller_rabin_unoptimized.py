import random
rounds = 64 #cos I saw it on the internet!
def mill(n):#returns true if prime
    commonfactors = [2,3,5,7,11,13,17,19,23,29]
    for i in commonfactors:#checks very common factors, prob removes like 80% of nums already
        if n in commonfactors:
            return True
        elif n%i == 0:
            return False
    s= 0
    d= n-1
    while d%2==0:
        s= s+1
        d = d//2
    def miller_rabin_single(n,a): # if n is composite will return false
        if a%n ==0:
            return True
        a_pow_d = pow(a,d,n) #we use this twice so we'll calculate it once and then keep it
        if (a_pow_d-1) == 0:
            return True
        #now squaring cycle
        if a_pow_d == n-1:
            return True
        for i in range(s-1):
            a_pow_d = (a_pow_d*a_pow_d)%n
            if a_pow_d == n-1:
                return True
        return False
    
    deterministicbases = []
    #deterministic base check, search up https://miller-rabin.appspot.com/ and https://oeis.org/A014233
    if 0 < n < 341531:
        deterministicbases = [9345883071009581737]
    elif 341531 < n < 1050535501:
        deterministicbases = [336781006125,9639812373923155]
    elif 1050535501 < n < 350269456337:
        deterministicbases = [4230279247111683200,14694767155120705706,16641139526367750375]       
    elif 350269456337 < n < 68631876934741:
        deterministicbases = [2, 2411878016334956535, 6013387904567421573, 5659550249276598413]
    elif 68631876934741 < n < 7999252175582851:
        deterministicbases = [2, 4130806001517, 149795463772692060, 186635894390467037, 3967304179347715805]
    elif 7999252175582851 < n < 585226005592931977:
        deterministicbases = [2, 123635709730000, 9233062284813009, 43835965440333360, 761179012939631437, 1263739024124850375]
    elif 585226005592931977 < n < 18446744073709551616:
        deterministicbases = [2, 325, 9375, 28178, 450775, 9780504, 1795265022]
    elif n == 341531: #now check gaps in deterministic bases cos perfectionism
        return "239*1429"
    elif n == 1050535501:
        return False, "12251*85751"
    elif n == 350269456337:
        return False, "197279*1775503"
    elif n == 68631876934741:
        return False, "5857981*11715961"
    elif n == 7999252175582851:
        return False, "9227*894923*968731"
    elif n == 585226005592931977:
        return False, "382500329*1530001313"
    elif n == 18446744073709551616:
        return False, "2^64"
    if len(deterministicbases) > 0:
        checkbool = True
        for i in deterministicbases:
            nbool = miller_rabin_single(n, i)
            checkbool = checkbool and nbool
        return checkbool
    if n> 18446744073709551616:
        bases = [2]
        for i in range(0, rounds):
            bases.append(random.randint(3,n-1))
        checkbool = True
        for i in bases:
            nbool = miller_rabin_single(n, i)
            checkbool = checkbool and nbool
        return checkbool
print(mill(int(input("what number:"))))


    
