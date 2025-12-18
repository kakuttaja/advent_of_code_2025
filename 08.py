from itertools import combinations

def dist2(a, b):
    dx = a[0] - b[0]
    dy = a[1] - b[1]
    dz = a[2] - b[2]
    return dx*dx + dy*dy + dz*dz

def get_parent(x, parent):
    while x != parent[x]:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def union(a, b, parent, size):
    ra = get_parent(a, parent)
    rb = get_parent(b, parent)
    if ra == rb:
        return False
    if size[ra] < size[rb]:
        ra, rb = rb, ra
    parent[rb] = ra
    size[ra] += size[rb]
    return True

def main(P2 = False):
    coords = [tuple(map(int, i.strip().split(','))) for i in open(__file__.replace('py', 'txt'), 'r').readlines()]

    edges = sorted(combinations(coords, 2), key=lambda ab: dist2(*ab))
    parent = {p: p for p in coords}
    size   = {p: 1 for p in coords}
    
    if P2:
        N = len(coords)
        while True:
            for a, b in edges:
                res = union(a, b, parent, size)
                if res:
                    N -= 1
                    if N == 1:
                        return a[0] * b[0]

    N = 1000
    for a, b in edges[:N]:
        union(a, b, parent, size)
    
    p = 1
    for n in sorted(size.values(), reverse=True)[:3]:
        p *= n
    return p

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

