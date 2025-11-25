import pulp as pl
from itertools import product
import time


def to_base3_list(n,m):
    digits = []
    for i in range(m):
        digits.append(n % 3)
        n //= 3
    return tuple(digits)
add_rect = dict()
add_rect[(1,1)] = []
add_rect[(2,1)] = []
for us in range(2):
    for bit in range(2):
        rect = [set(),set()]
        rect[us] = {(bit,)}
        rect[1-us] = {(0,),(1,),(2,)}
        add_rect[(1,1)].append(tuple(rect))

def get_rectangles(k,t):
    if t==0:
        s = set(product([0, 1, 2], repeat=k))
        return [(s,s)]
    ans = []
    if k>t:
        res_1 = get_rectangles(k-1,t)
        for r in res_1:
           # print(dobrodob(r))
            ans.append(dobrodob(r))
    res_2 = get_rectangles(k - 1, t - 1)
    for r in res_2:
        for i in range(5):
            v=desh(i)
            #print(zlodobob(r,v))
            ans.append(zlodob(r,v))
    if (k,t) in add_rect:
        ans.extend(add_rect[(k,t)])
    return ans
def desh(x):
    if x == 4:
        return (0, 1), (0, 1)
    else:
        return (x % 2, 2), (x // 2, 2)

def dobrodob(rect):
    new_rect = (set(),set())
    for x in rect[0]:
        for y in range(3):
            new_rect[0].add(x+(y,))
    for x in rect[1]:
        for y in range(3):
            new_rect[1].add(x+(y,))
    return new_rect[0],new_rect[1]
def zlodob(rect,v):
    new_rect = (set(),set())
    for x in rect[0]:
        for y in v[0]:
            new_rect[0].add(x+(y,))
    for x in rect[1]:
        for y in v[1]:
            new_rect[1].add(x+(y,))
    return new_rect[0], new_rect[1]

def calc_ans(k,t):
    rectangles = get_rectangles(k,t)
    #print(time.time()-x)
    prob = pl.LpProblem("Minimize", pl.LpMinimize)
    vars = []
    for i in range(len(rectangles)):
        vars.append(pl.LpVariable(f"a{i}", lowBound=0))
    prob+=sum(vars)
    for i in range(3**k):
        for j in range(3**k):
            g = 0
            for h in range(len(rectangles)):
                r=rectangles[h]
                if to_base3_list(i,k) in r[0] and to_base3_list(j,k) in r[1]:
                    g+=vars[h]

            prob+=g>=1
    #print(time.time()-x)
    paral_solve(prob)
    c = pl.value(prob.objective)
    return c ** (1 / t)

'''    print("status:", pl.LpStatus[prob.status])
    c = pl.value(prob.objective)
    print("opt value:", c)
    print(c**(1/t))
    for i in range(len(rectangles)):
        print(f"{i}: {vars[i].varValue}")
'''

'''for k in range(6,100):
    for t in range(1,k+1):
        print(k,t,calc_ans(k,t))
'''

print(get_rectangles(1,1))
def paral_solve(prob):
    log_file = "solver_log.txt"

    # Запуск решателя с выводом в лог-файл
    solver = pl.PULP_CBC_CMD(msg=True, timeLimit=None, logPath=log_file)

    # Запускаем solve в отдельном процессе
    import threading  # Для выполнения solve в фоне

    def solve_problem():
        prob.solve(solver)

    # Создаем поток для фоновой работы solve() (чтобы извлекать логи параллельно)
    solve_thread = threading.Thread(target=solve_problem)
    solve_thread.start()

    # Периодически читаем лог-файл и выводим содержимое
    '''print("Начинаем решение...")
    while solve_thread.is_alive():  # Пока решатель работает
        time.sleep(30)  # Пауза между обновлениями
        try:
            with open(log_file, "r") as f:
                lines = f.readlines()
                print("Последние строки логов:")
                print("".join(lines[-5:]))  # Выводим последние 5 строк
        except FileNotFoundError:
            # Лог-файл еще не создан
            pass
    '''
    # Дожидаемся завершения потока решения
    solve_thread.join()
    '''print("Решение завершено!")

    # Итоговое решение
    print("Статус решения:", pl.LpStatus[prob.status])
    for v in prob.variables():
        print(v.name, "=", v.varValue)
    print("Оптимальное значение целевой функции:", pl.value(prob.objective))
    '''
for k in range(1,5):
    for t in range(1,k+1):
        x = time.time()
        print(k,t,calc_ans(k,t))
        #print(time.time()-x)