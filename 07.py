from collections import deque
import functools


def main(P2 = False):
    grid = {i+j*1j: v for i,r in enumerate(open(__file__.replace('py', 'txt'), 'r').read().split())
                      for j,v in enumerate(r)}
    S = [k for k, v in grid.items() if v == 'S'][0]
    ans = 0
    if not P2:
        beams = deque([(S + 1)])
        visited = set()
        while beams:
            cur = beams.popleft()
            if cur in visited:
                continue
            visited.add(cur)
            nxt = cur + 1
            nxt_val = grid.get(nxt, None)
            if nxt_val == '.':
                beams.appendleft(nxt)
            elif nxt_val == '^':
                for d in (+1j, -1j):
                    beams.append(nxt + d)
                ans += 1
            elif nxt_val == None:
                continue
    if P2:
        # Shrimply memoize it.
        @functools.cache
        def rec(cur):
            if cur not in grid:
                return 0
            nxt = cur + 1
            if nxt not in grid:
                return 1
            if grid[nxt] == "^":
                return rec(nxt + 1j) + rec(nxt - 1j)
            return rec(nxt)
        return rec(S + 1)
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

