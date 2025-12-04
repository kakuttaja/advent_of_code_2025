

def main(P2 = False):
    input_file = open(__file__.replace('py', 'txt'), 'r').read().strip().replace('\n', '')
    ans = 0
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

