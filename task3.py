import math

# Функция расчёта для M/M/k/n 
def mmk_limited(lam, mu, k, n):
    rho = lam / mu     # загрузка системы
    psi = rho / k      # загрузка системы (на канал)
    sum = 0
    for i in range(k+1):
        sum += (rho**i) / math.factorial(i)
    P0 = sum + ((rho**k / math.factorial(k)) * ((1 - psi**n+1) / (1 - psi)))   # Вероятность простоя
    P0 = P0**(-1)

    P_refus = rho**(k+n) / (math.factorial(k) + k**n) * P0                     # Вероятность отказа

    Lq = rho**(k+1) / k * math.factorial(k)
    Lq = Lq * (1 - ((n + 1) * psi**n) + (n * psi**(n+1))) * P0                 # Среднее число заявок в очереди

    Q = 1 - P_refus        # Средняя пропускная способность
    A = lam * Q            # Абсолютная пропускная способность
    avg_busy = A / mu      # Средняя занятость каналов
    Tq = Lq / lam          # Среднее время ожидания заявки в очереди
    Lsis = Lq + avg_busy   # Среднее число заявок в системе
    Tser = 1.0 / mu        # Среднее время обслуживания заявки
    Tsis = Tq + Tser       # Среднее время пребывания заявки в системе

    return psi, P0, P_refus, Q, A, avg_busy, Lq, Lsis, Tq, Tser, Tsis

# Дано
lam = 5.0          # интенсивность потока заявок (заявок/час)
t_min = 2.0        # обслуживание заявки (мин)
k = 15             # вол-во каналов
n_queue = 3        # мест в очереди
T = 12.0           # часов работы системы
C = 85.0           # у.е. за заявку

# Расчёт
mu = 60.0 / t_min  # итненсивность обслуживания (заявок/час)
psi, P0, P_refus, Q, A, avg_busy, Lq, Lsis, Tq, Tser, Tsis = mmk_limited(lam, mu, k, n_queue)

print("Результаты:")
print(f"λ = {lam} заявок/час, μ = {mu:.2f} заявок/час, k={k}, n_queue={n_queue}")
print(f"Загрузка на канал (ψ) = {psi:.3f}")
print(f"P0 = {P0:.5f} → {P0:.3f}")
print(f"P_отк = {P_refus:.8f} → {P_refus:.3f}")
print(f"Q = {Q:.5f} → {Q:.3f}")
print(f"A = {A:.5f} заявок/час → {A:.3f}")
print(f"Ср. занятых каналов (заявок в обработке) = {avg_busy:.5f} → {avg_busy:.3f}")
print(f"Ср. длина очереди Lq = {Lq:.5f} → {Lq:.3f}")
print(f"Ср. число заявок в системе Lsis = {Lsis:.5f} → {Lsis:.3f}")
print(f"Ср. время ожидания Tq = {Tq:.5f} ч = {Tq*60:.2f} мин")
print(f"Ср. время обслуживания Tser = {Tser:.5f} ч = {Tser*60:.2f} мин")
print(f"Ср. время пребывания Tsis = {Tsis:.5f} ч = {Tsis*60:.2f} мин")

# Потери выручки
S_loss = C * lam * P_refus * T
print(f"\nПотеря выручки за T = {T} ч: Сумма потерь = {S_loss:.3f} у.е.")