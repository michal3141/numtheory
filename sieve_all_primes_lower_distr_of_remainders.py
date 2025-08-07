import sys
import math
from collections import Counter
import matplotlib.pyplot as plt


def main():
    primes = []
    with open('100000.txt', 'r') as f:
        for line in f:
            arr = line.strip().split()
            for elem in arr:
                primes.append(int(elem))
    l = []
    k = int(sys.argv[1])
    #n = int(sys.argv[2])
    p = primes[k-1]
    print('Original Prime:', p)
    print('Range:', p, p*p)
    print('----------------------------------------------------------')
    w_exp_ratios = []
    w_forbidden_ratios = []
    sieved = set()
    for j, pr in enumerate(primes[:k]):
        l = []
        for i in range(p, p*p):
            if i not in sieved:
                rem = i%pr
                l.append(rem)
                #if rem == 0 or rem == pr-2:
                if rem == 0:
                    sieved.add(i)
        print('Prime:', pr)
        print('Length(l):', len(l))
        #print(l)
        c = Counter(l)
        print(c)
        #forbidden_count = c[0] + c[pr-2]
        forbidden_count = c[0]
        #if pr == 2:
        #    forbidden_count /= 2
        forbidden_freq = forbidden_count / len(l)
        print('j:', j)
        print('Forbidden modulos count:', forbidden_count)
        print('Ratio of forbidden modulos:', forbidden_freq)
        if pr == 2:
            exp_ratio = 0.5
        else:
            exp_ratio = 1/pr
            #exp_ratio = 2/pr
        print('Expected ratio of forbidden modulos:', exp_ratio)
        print('Ratio of forbidden modulos weighted by p:', forbidden_freq*pr)
        w_forbidden_ratios.append(forbidden_freq*pr)
        w_exp_ratios.append(exp_ratio*pr)
        print('----------------------------------------------------------')
        #plt.bar(c.keys(), c.values())
        #plt.show()
    print('Length(sieved):', len(sieved))
    print('Twins:', p*p-p-len(sieved))
    x = []
    for i in range(len(w_forbidden_ratios)):
        print(i, primes[i], w_forbidden_ratios[i], w_exp_ratios[i])
        x.append(i)
    plt.scatter(x, w_exp_ratios)
    plt.scatter(x, w_forbidden_ratios)
    plt.show()

if __name__ == '__main__':
    main()
