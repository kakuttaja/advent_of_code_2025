

def main(P2 = False):
    input_file = open(__file__.replace('py', 'txt'), 'r')
    grid = {i+j*1j: v for i,r in enumerate(input_file.read().split())
                      for j,v in enumerate(r)}
    pos = set([p for p in grid.keys() if grid[p] != '.'])
    ans = 0
    # if not P2:
    while True:
        old = ans
        for p in list(pos):
            c = 0
            if grid.get(p) == '.': continue
            for m in (1, -1, +1j, -1j, 1+1j, 1-1j, -1+1j, -1-1j):
                p2 = p + m
                c = c + 1 if grid.get(p2, '.') != '.' else c
                if c >= 4: break
            else:
                if P2:
                    grid[p] = '.'
                    pos.remove(p)
                ans += 1
        if not P2 or old == ans: break
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

