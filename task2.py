import math

# Функция расчёта характеристик M/M/k
def mmk_inf(rho, k):
    if rho/k >= 1:
        return None  # нестационарно
    # Сумма для P0
    s = 0.0
    for i in range(k+1): 
        s += (rho**i) / math.factorial(i)
    term = (rho**k+1) / math.factorial(k) * 1/(k - rho)
    P0 = 1 / (s + term)
    # L обсл
    Lq = ((rho**k) * (rho/k)) / (math.factorial(k) * (1 - rho/k)**2) * P0
    # L сист
    Lsis = Lq + rho
    return P0, Lq, Lsis

# Дано
lam_day = 48          # интенсивность входного потока (заявок/сутки)
t_min = 10            # среднее время обслуживания (минут)
alpha = 6             # коэффициент затрат (коэффициент затрат)
n_queue = 4           # число заявок (для вероятности)

# Приведение к часам
lam = lam_day / 24    # интенсивность входного потока (заявок/час)
mu = 60 / t_min       # интенсивность обслуживания (заявок/час)
rho = lam / mu        # загрузка системы

# Поиск kmin
k = 1
k_min = 1
k_opt = 1
min_C = float('inf')
Tser = 1/mu
while True:
    res = mmk_inf(rho, k)
    if res is None:
        # Если условие стационарности для текущего кол-ва потоков не выполнено увеличиваем k_min
        k_min+=1
        continue
    P0, Lq, Lsis = res
    C = k/lam + alpha * Tser
    # Если затрат стало меньше при текущем кол-ве потоков, то k_opt = k
    if C < min_C:
        min_C = C
        k_opt = k
    if k > 1 and C > min_C:  # C начало расти, начит оптимальное значение найдено
        break
    k += 1

print(f"kmin = {k_min}, kopt = {k_opt}")

# Характеристики при k = k_min
P0, Lq, Lsis = mmk_inf(rho, k_min)
print(f"\nХарактеристики при минимальном k = {k_min}:")
print(f"P0 = {P0:.5f} → {P0:.3f}")
print(f"Lq = {Lq:.5f} → {Lq:.3f}")
print(f"Lser = {rho:.5f} → {rho:.3f}")
print(f"Lsis = {Lsis:.5f} → {Lsis:.3f}")
print(f"Tq = {Lq/lam:.5f} ч → {Lq/lam*60:.1f} мин")
print(f"Tser = {Tser:.5f} ч → {Tser*60:.1f} мин")
print(f"Tsis = {Lq/lam + Tser:.5f} ч → {(Lq/lam + Tser)*60:.1f} мин")
print(f"C(k) = {k_min/lam + alpha * Tser:.5f}")

# Характеристики при k = k_opt
P0, Lq, Lsis = mmk_inf(rho, k_opt)
print(f"\nХарактеристики при оптимальном k = {k_opt}:")
print(f"P0 = {P0:.5f} → {P0:.3f}")
print(f"Lq = {Lq:.5f} → {Lq:.3f}")
print(f"Lser = {rho:.5f} → {rho:.3f}")
print(f"Lsis = {Lsis:.5f} → {Lsis:.3f}")
print(f"Tq = {Lq/lam:.5f} ч → {Lq/lam*60:.1f} мин")
print(f"Tser = {Tser:.5f} ч → {Tser*60:.1f} мин")
print(f"Tsis = {Lq/lam + Tser:.5f} ч → {(Lq/lam + Tser)*60:.1f} мин")
print(f"C(k) = {k_opt/lam + alpha * Tser:.5f}")

# Вероятность очереди <= n_queue
P_le_n = 1 - P0 * (rho/k_opt)**(n_queue+1)
print(f"\nВероятность очереди не более {n_queue} заявок = {P_le_n:.5f} → {P_le_n:.3f}")