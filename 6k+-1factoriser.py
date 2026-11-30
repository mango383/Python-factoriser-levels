import time

#initialisation sequence initiated beep boop
inputnum = int(input("what number:"))
percentdone = 0
start = time.perf_counter()  # START TIMER
def primefactorise(num):
    factors = []
    factorsfilt = []
    finalfactorisation = ''
    while num%2 ==0: #this block of code removes all factors of 2
        num = num//2 
        factors.append(2)
    while num%3 ==0: #this code remove all fctors of 3
        num = num//3
        factors.append(3)
    #now we can check numbers that are 6k+1 or 6k-1 since all primes above 3 are in this form, by simple
    #modular arithmetic
    #using same checking code as the 2 and 3 checking codes
    k = 1
    while ((6*k)-1)**2 <= num:
        while num%((6*k)-1) ==0: #similar to the 2 and 3 removing blocks, removes 6k-1
                num = num//((6*k)-1)
                factors.append(((6*k)-1))

        while num%((6*k)+1) ==0: #removes 6k+1
                num = num//((6*k)+1)
                factors.append(((6*k)+1))
        k=k+1
        #all factors now will be greater than the sqrt(num) and must be prime

    if num>1:
          factors.append(int(num))

    end = time.perf_counter() #end timer before formatting 

#transforms list of factors into nice clean prime factorisation, first getting types of primes, only 1 of each
    for i in factors:
        if i not in factorsfilt:
            factorsfilt.append(i)

    #if len(factors) ==1:
            # print("PRIME JACKPOT")
#time taken printer
    print(f"Time taken: {end - start:.6f} seconds")
#constructs the formatted final factorisation
    for i in factorsfilt:
        if factors.count(i)==1: #counts how many of each factor there is
            finalfactorisation = finalfactorisation+f"{str(i)}" + '*' #if there is only one of this factor, no "^" symbol
        else:
            finalfactorisation = finalfactorisation+f"{str(i)}^{factors.count(i)}" + '*' #else add the factor, its exponent, and "*" 
    return(finalfactorisation[0:-1]) #removes the final * through string splicing

print(primefactorise(inputnum))
