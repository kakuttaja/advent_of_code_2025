

def main(P2 = False):
    input_file = open(__file__.replace('py', 'txt'), 'r').read().strip().replace('\n', '')
    numranges = [tuple(map(int, i.split('-'))) for i in input_file.split(',')]
    ans = 0
    for n1, n2 in numranges:
        for n in range(n1, n2 + 1):
            s = str(n)
            if not P2:
                s1, s2 = s[:len(s) // 2], s[len(s) // 2:]
                if s1 == s2: 
                    ans += n
            else:
                for i in range(1, len(s) // 2 + 1):
                    if len(s) % i != 0: continue
                    f = True
                    l = s[:i]
                    os = s[i:]
                    while os:
                        cmp = os[:i]
                        if l != cmp:
                            break
                        os = os[i:]
                    if f and not os:
                        ans += n
                        break
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")
