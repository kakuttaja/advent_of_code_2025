

def main(P2 = False):
    input_file = open(__file__.replace('py', 'txt'), 'r').read().strip()
    grids = []
    shapes = []
    for group in input_file.split('\n\n'):
        group = group.split('\n')
        idx = group[0]
        if "x" in idx:
            # grid information
            for part in group:
                size, counts = part.split(':')
                x, y = tuple(map(int, size.split('x')))
                counts = tuple(map(int, counts.strip().split()))
                grids.append((x, y, counts))
        else:
            # Always a 3x3 shape
            shape = [group[1].strip(), group[2].strip(), group[3].strip()]
            shapes.append(shape)
    
    # Hahahahahahahahaha. Of course.
    certain_fits = 0
    for w, h, counts in grids:
        size = sum(counts)
        if w // 3 * h // 3 >= size:
            certain_fits += 1
    # The grids are either too small to fit the packages, or noticeably larger.
    # Thank god.
    return certain_fits

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(f"This took {round(perf_counter() - start, 2)}s")

