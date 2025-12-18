import re
from collections import deque
from ortools.sat.python import cp_model
from tqdm import tqdm

def solver(buttons, target):
    m = len(target)
    n = len(buttons)
    model = cp_model.CpModel()

    # Upper bound for x_j: can't press it more than the smallest target
    ubs = []
    for btn in buttons:
        ubs.append(min(target[i] for i in btn))
    x = [model.NewIntVar(0, ubs[j], f"x{j}") for j in range(n)]

    # For each counter idx, sum of presses of buttons that include idx equals target[idx]
    for idx in range(m):
        model.Add(sum(x[j] for j, btn in enumerate(buttons) if idx in btn) == target[idx])

    model.Minimize(sum(x))
    solver = cp_model.CpSolver()
    solver.Solve(model)
    return int(solver.ObjectiveValue())

def main(P2 = False):
    input_file = open(__file__.replace('py', 'txt'), 'r').readlines()
    machines = []
    for line in input_file:
        line = line.strip()
        lights = re.findall("[\.?#?]", line)
        buttons = [tuple(map(int, i.split(','))) for i in re.findall(r"\((\d+(?:,\d+)*)\)", line)]
        jolts = [tuple(map(int, i.split(','))) for i in re.findall(r"\{(\d+(?:,\d+)*)\}", line)]
        machines.append((lights, buttons, jolts))
    ans = 0
    if not P2:
        for machine in machines:
            target, buttons, jolts = machine
            target = [1 if i == "#" else 0 for i in target]
            lights = [0] * len(target)

            # BFS?
            q = deque([(lights, 0)])
            states = set()
            best = float('inf')
            while q:
                lights, rounds = q.popleft()
                if rounds >= best:
                    continue
                if lights == target:
                    best = min(best, rounds)
                    ans += rounds
                    break
                if tuple(lights) in states: continue
                states.add(tuple(lights))
                for btn in buttons:
                    new_state = [i for i in lights]
                    for idx in btn:
                        new_state[idx] ^= 1
                    if tuple(new_state) not in states:
                        q.append((new_state, rounds + 1))
    else:
        for machine in machines:
            lights, buttons, target = machine
            target = list(target[0])
            state = [0] * len(target)

            # Way too broad for BFS
            # let's go SAT solvers!!!!

            ans += solver(buttons, target)
    return ans

if __name__ == '__main__':
    from time import perf_counter
    start = perf_counter()
    print(main())
    print(main(P2=True))
    print(f"This took {round(perf_counter() - start, 2)}s")

