import numpy as np

def main(P2 = False):
    ans = 0
    if not P2:
        worksheet = np.loadtxt(__file__.replace('py', 'txt'), dtype=str).T
        for col in worksheet:
            op = col[-1]
            eq = op.join(col[:-1])
            ans += eval(eq)
    if P2:
        worksheet = []
        for line in open(__file__.replace('py', 'txt'), 'r').readlines():
            t = []
            for v in line.replace('\n', ''):
                t.append(v)
            worksheet.append(t)
        worksheet = np.array(worksheet).T
        op = None
        eq = ""
        for line in worksheet:
            _op = line[-1]
            if _op != ' ':
                op = _op
            nums = ''.join(i for i in line if i in '1234567890')
            if eq and nums:
                eq += op + nums
            elif nums:
                eq = nums
            if np.all(line == ' '):
                ans += eval(eq)
                eq = ""
        ans += eval(eq)
        eq = ""
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

