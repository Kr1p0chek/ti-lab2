import math

# Дано
n = 12       # кол-во источников заявок
k = 3        # кол-во каналов обслуживания
lam = 1.4    # интенсивность потока заявок от одного источника
t = 0.2      # среднее время обслуживания одной заявки (час)

mu = 1.0 / t      # интенсивность потока обслуживаний (заявок в час)
rho = lam / mu    # нагрузка системы

P0 = 0
for i in range(k+1):
    P0 += (math.factorial(n) / (math.factorial(n-i) * math.factorial(i))) * rho**i
for i in range(3+1, n+1):
    P0 += (math.factorial(n) / (math.factorial(n-i) * math.factorial(k) * k**(i-k))) * rho**i
P0 = P0**(-1)     # вероятность простоя системы

P = []     # предельные вероятности состояний системы
for i in range(n+1):
    if i <= k:
        pi = (math.factorial(n) / (math.factorial(n-i) * math.factorial(i))) * rho**i
        pi = pi * P0
    else:
        pi = (math.factorial(n) / (math.factorial(n-i) * math.factorial(k) * k**(i-k))) * rho**i
        pi = pi * P0
    P.append(pi)

avg_load = 0    
for i in range(1, k+1):
    avg_load += i * P[i]
term = 0
for i in range(k+1, n+1):
    term += P[i]
avg_load += (k * term)         # среднее число занятых каналов
avg_free = k - avg_load     # среднее число свободных каналов

A = mu * avg_load           # абсолютная пропускная способность
Lsis = n - (A / lam)        # среднее число заявок в системе
Lq = Lsis - avg_load        # среднее число заявок в очереди
Tsis = Lsis / A             # среднее время в системе
Tq = Lq / A                 # среднее время в очереди

Pq = 1 - sum(P[i] for i in range(0, k+1))    # вероятность возникновения очереди

print(f"λ = {lam} заявок/день, μ = {mu:.3f} заявок/день, \n{n} источников заявок, {k} каналов обслуживания")
print("Предедльные вероятности состояний системы:")
for i in range(len(P)):
    print(f"P{i} = {P[i]:.5f} → {P[i]:.3f}")
print(f"Абсолютная пропускная способность A = {A:.5f} → {A:.3f} заявок/час")
print(f"Относительная пропускная способность Q = 1 (всегда для замкнутых СМО)")
print(f"Вероятность возникновения очереди Pq = {Pq:.5f} → {Pq:.3f}")
print(f"Среднее число занятых каналов = {avg_load:.5f} → {avg_load:.3f}")
print(f"Среднее число свободных каналов = {avg_free:.5f} → {avg_free:.3f}")
print(f"Ср. длина очереди Lq = {Lq:.5f} → {Lq:.3f}")
print(f"Ср. число заявок в системе Lsis = {Lsis:.5f} → {Lsis:.3f}")
print(f"Ср. время ожидания Tq = {Tq:.5f} часов → {Tq:.3f} часов")
print(f"Ср. время пребывания Tsis = {Tsis:.5f} часов → {Tsis:.3f} часов")
print(f"Ср. время обслуживания Tser = {t:.5f} часов → {t:.3f} часов")

