def mmk0(rho, k):
    # Вычисление суммы ряда S = sum (rho^i / i!)
    fact = 1.0
    terms = [1.0]  # i=0
    for i in range(1, k+1):
        fact *= i
        terms.append(rho**i / fact)
    S = sum(terms)
    # Вероятности состояний
    P = [t / S for t in terms]
    # Характеристики
    P_loss = P[k]                     # вероятность отказа
    Q = 1 - P_loss                    # относительная пропускная способность
    A = lam * Q                       # абсолютная пропускная способность
    avg_busy = A / mu                 # среднее число занятых каналов
    load_factor = avg_busy / k        # коэффициент загрузки (доля занятых каналов)
    return P, P_loss, Q, A, avg_busy, load_factor

# Дано
alpha = 1.0          # время обслуживания, час
n_requests_day = 36  # заявок в сутки
k_given = 4          # заданное число каналов

# Перевод в часовые единицы
lam = n_requests_day / 24   # интенсивность потока заявок (заявок/час)
mu = 1 / alpha              # интенсивность обслуживания (заявок/час)
rho = lam / mu              # загрузка системы

# Поиск минимального k, при котором Q >= 0.95
k_min = 1
while True:
    _, P_loss, Q, _, _, _ = mmk0(rho, k_min)
    if Q >= 0.95:
        break
    k_min += 1
print(f"Минимальное число каналов: k_min = {k_min}")

# Расчёт для заданного k = k_given
P, P_loss, Q, A, avg_busy, load = mmk0(rho, k_given)
print(f"\nРезультаты для k = {k_given}:")
print(f"Вероятности состояний: {[round(p,5) for p in P]}")
print(f"P_отк = {P_loss:.5f} → {P_loss:.3f}")
print(f"Q = {Q:.5f} → {Q:.3f}")
print(f"A = {A:.5f} заявок/час → {A:.3f}")
print(f"Ср. число занятых каналов = {avg_busy:.5f} → {avg_busy:.3f}")
print(f"Коэффициент загрузки = {load:.5f} → {load:.3f}")