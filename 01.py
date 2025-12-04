

def main():
    input_file = open(__file__.replace('py', 'txt'), 'r').read()
    moves = [(i[0], int(i[1:])) for i in input_file.split()]
    cur, ans = 50, 0

    P2 = True
    while moves:
        direction, num = moves.pop(0)
        d = 1 if direction == 'R' else -1

        if not P2:
            cur += num * d
            cur %= 100
            if cur < 0: cur = 100 + cur
            if cur == 0: ans += 1
        # P2
        while P2 and num:
            cur += d
            cur %= 100
            if cur == 0: ans += 1
            num -= 1
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(f"This took {round(perf_counter() - start, 2)}s")