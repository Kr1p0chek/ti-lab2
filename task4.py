import math

def mmk_time_limited(lam, mu, nu, k, eps):
    rho = lam / mu     # приведенная интенсивность нагрузки (a)
    beta = nu / mu     # коэффициент ухода
    psi = rho / k      # коэффициент загрузки каналов обслуживания
    
    # Расчет вероятности простоя P0 
    sum1 = 0.0
    for i in range(k + 1):
        sum1 += (rho**i) / math.factorial(i)
    
    sum2 = 0.0
    j = 1
    prod = 1.0
    while True:
        prod *= (k + j * beta)
        term = (rho**(k+j)) / (math.factorial(k) * prod)
        sum2 += term
        
        if term < eps * 0.001: 
            break
        j += 1
    
    P0 = (sum1 + sum2)**(-1)

    # Расчет средней длины очереди Lq
    sum_q = 0.0
    j = 1
    prod = 1.0
    while True:
        prod *= (k + j * beta)
        term = j * (rho**(k+j)) / (math.factorial(k) * prod)
        sum_q += term
        
        if term < eps * 0.001:
            break
        j += 1
    Lq = P0 * sum_q

    # Расчет остальных параметров
    v_leave = nu * Lq          # Интенсивность ухода заявок из очереди (заявок/мин)
    A = lam - v_leave          # Абсолютная пропускная способность (обслуженные заявки)
    Q = A / lam                # Вероятность того, что заявка будет обслужена    
    avg_busy = A / mu          # Среднее число занятых каналов 
    
    Lsis = Lq + avg_busy       # Среднее число заявок в системе
    Tq = Lq / lam              # Среднее время ожидания заявки в очереди
    Tser = 1.0 / mu            # Среднее время обслуживания заявки
    Tsis = Lsis / lam          # Среднее время пребывания заявки в системе

    return psi, P0, Q, A, avg_busy, Lq, Lsis, Tq, Tser, Tsis

# Дано
lam = 0.6          # интенсивность потока заявок (заявок/мин)
t_min = 2.5        # время обслуживания заявки одним каналом (мин)
k = 3              # кол-во каналов обслуживания
omega = 12.0       # максимальное время ожидания в очереди (мин)
C = 300.0          # средний доход от одной обслуженной заявки (у.е.)
eps = 0.01         # точность расчета для бесконечных сумм

# Расчёт
mu = 1.0 / t_min   # интенсивность обслуживания (заявок/мин)
nu = 1.0 / omega   # интенсивность ухода (заявок/мин)

psi, P0, Q, A, avg_busy, Lq, Lsis, Tq, Tser, Tsis = mmk_time_limited(lam, mu, nu, k, eps)

print(f"λ = {lam} заявок/мин, μ = {mu:.3f} заявок/мин, k={k}, ω={omega} мин")
print(f"Загрузка на канал (ψ) = {psi:.3f}")
print(f"P0 = {P0:.5f} → {P0:.3f}")
print(f"Q (вероятность обслуживания) = {Q:.5f} → {Q:.3f}")
print(f"Абсолютная пропускная способность A = {A:.5f} заявок/мин → {A:.3f}")
print(f"Ср. заявок в обработке (занятых каналов) = {avg_busy:.5f} → {avg_busy:.3f}")
print(f"Ср. длина очереди Lq = {Lq:.5f} → {Lq:.3f}")
print(f"Ср. число заявок в системе Lsis = {Lsis:.5f} → {Lsis:.3f}")
print(f"Ср. время ожидания Tq = {Tq:.5f} мин → {Tq:.3f} мин")
print(f"Ср. время обслуживания Tser = {Tser:.5f} мин → {Tser:.3f} мин")
print(f"Ср. время пребывания Tsis = {Tsis:.5f} мин → {Tsis:.3f} мин")

# Потери выручки
v_leave = nu * Lq
D_losses = C * v_leave
print(f"\nПотери дохода:")
print(f"ν_уход = {v_leave:.3f} заявок/мин")
print(f"Д_потерь = {D_losses:.3f} у.е. в минуту")
