

def main(P2 = False):
    input_file = open(__file__.replace('py', 'txt'), 'r').read().strip().split('\n\n')
    ans = 0
    ranges = []
    for s in input_file[0].split('\n'):
        s1, s2 = tuple(map(int, s.split('-')))
        ranges.append((s1, s2))
    if not P2:
        for ingredient in tuple(map(int, input_file[1].split())):
            f = False
            for (s1, s2) in ranges:
                if s1 <= ingredient <= s2:
                    f = True
                    break
            if f:
                ans += 1
    if P2:
        prev = None
        for (s1, s2) in sorted(ranges, key=lambda x: x[0]):
            if not prev:
                prev = (s1, s2)
                continue
            if prev[1] >= s1:
                prev = (prev[0], max(prev[1], s2))
            else:
                ans += prev[1] - prev[0] + 1
                prev = (s1, s2)
        ans += prev[1] - prev[0] + 1
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

