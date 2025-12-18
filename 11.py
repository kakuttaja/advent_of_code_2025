import functools

def main(P2 = False):
    input_file = open(__file__.replace('py', 'txt'), 'r').readlines()
    paths = {}
    for line in input_file:
        path, destinations = line.strip().split(':')
        destinations = destinations.strip().split(' ')
        paths[path] = destinations
    
    @functools.cache
    def rec(pos, dac=True, fft=True):
        if pos == "out" and dac and fft:
            return 1
        if pos not in paths: return 0
        nxt = paths[pos]
        r = 0
        for path in nxt:
            if pos == "dac": dac = True
            if pos == "fft": fft = True
            r = r + rec(path, dac, fft)
        return r
    return rec("you") if not P2 else rec("svr", False, False)

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

