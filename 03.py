import functools


def main(P2 = False):
    input_file = open(__file__.replace('py', 'txt'), 'r').read().strip().split()
    ans = 0
    for bank in input_file:
        L = 12 if P2 else 2
        seq = ""
        while L:
            remaining = bank if L == 1 else bank[:-(L - 1)]
            nxt = str(max(int(i) for i in remaining))
            seq += nxt
            bank = bank[bank.find(nxt) + 1:]
            L -= 1
        ans += int(seq)
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

