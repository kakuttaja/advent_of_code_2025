from collections import deque

def main(P2 = False):
    coords = [tuple(map(int, i.strip().split(','))) for i in open(__file__.replace('py', 'txt'), 'r').readlines()]
    ans = 0
    if not P2:
        for i in range(len(coords) - 1):
            for j in range(i + 1, len(coords)):
                a, b = coords[i], coords[j]
                dx = abs(a[0] - b[0]) + 1
                dy = abs(a[1] - b[1]) + 1
                # print(a, b, dx, dy, dx * dy)
                ans = max(ans, dx * dy)
        return ans
    
    # P2 is about coordinate compression!!!!
    xs, ys = set(), set()
    for x, y in coords:
        xs.add(x)
        xs.add(x + 1)
        ys.add(y)
        ys.add(y + 1)

    cmpx = [x for x, y in coords]
    cmpy = [y for x, y in coords]
    minx = min(cmpx); maxx = max(cmpx)
    miny = min(cmpy); maxy = max(cmpy)
    xs.add(minx - 1); xs.add(maxx + 2)
    ys.add(miny - 1); ys.add(maxy + 2)

    sortedx = sorted(xs)
    sortedy = sorted(ys)

    compx = {x:i for i, x in enumerate(sortedx)}
    compy = {y:i for i, y in enumerate(sortedy)}
    
    width = len(sortedx) - 1
    height = len(sortedy) - 1

    # Create walls
    grid = []
    for _ in range(height):
        grid.append(['.'] * width)
    
    N = len(coords)
    for k in range(N):
        (x1, y1) = coords[k]
        (x2, y2) = coords[(k + 1) % N]
        # All consecutive points are connected
        # either horizontally or vertically!

        if x1 == x2:
            x = x1
            ylo, yhi = sorted((y1, y2))
            ix = compx[x]
            jy0 = compy[ylo]
            jy1 = compy[yhi + 1]
            for jy in range(jy0, jy1):
                grid[jy][ix] = 'X'

        elif y1 == y2:
            y = y1
            xlo, xhi = sorted((x1, x2))
            jy = compy[y]
            ix0 = compx[xlo]
            ix1 = compx[xhi + 1]
            for ix in range(ix0, ix1):
                grid[jy][ix] = 'X'

    outside = [[False] * width for _ in range(height)]
    q = deque([(0, 0)])
    outside[0][0] = True

    while q:
        x0, y0 = q.popleft()
        for dx, dy in ((1,0), (-1,0), (0,1), (0,-1)):
            x1, y1 = x0 + dx, y0 + dy
            if 0 <= x1 < width and 0 <= y1 < height:
                if not outside[y1][x1] and grid[y1][x1] != 'X':
                    outside[y1][x1] = True
                    q.append((x1, y1))

    w = [sortedx[i + 1] - sortedx[i] for i in range(width)]
    h = [sortedy[j + 1] - sortedy[j] for j in range(height)]

    ps = [[0] * (width + 1) for _ in range(height + 1)]
    for y in range(height):
        row_sum = 0
        for x in range(width):
            allowed = (grid[y][x] == 'X') or (not outside[y][x])
            # How many tiles each cell contributes to the area
            # Outside cells contribute 0, otherwise they accumulate.
            if allowed:
                row_sum += w[x] * h[y]
            ps[y + 1][x + 1] = ps[y][x + 1] + row_sum

    for i in range(len(coords) - 1):
        for j in range(i + 1, len(coords)):
            a, b = coords[i], coords[j]
            l = min(a[0], b[0]); r = max(a[0], b[0])
            bot = min(a[1], b[1]); top = max(a[1], b[1])

            A = (r - l + 1) * (top - bot + 1)

            ix0 = compx[l]
            ix1 = compx[r + 1]
            iy0 = compy[bot]
            iy1 = compy[top + 1]

            # Remove the lower bounds to get the real rectangle.
            good = ps[iy1][ix1] - ps[iy0][ix1] - ps[iy1][ix0] + ps[iy0][ix0]
            if good == A:
                ans = max(ans, A)
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

