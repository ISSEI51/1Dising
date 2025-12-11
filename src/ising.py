import random


def initial_spins(N: int):
    """ランダム初期状態 (+1/-1)"""
    return [random.choice([-1, 1]) for _ in range(N)]


def energy(spins, J=1.0):
    """1Dイジング模型のエネルギー H = -J Σ σ_i σ_{i+1}"""
    N = len(spins)
    E = 0.0
    for i in range(N):
        j = (i + 1) % N  # 周期境界条件
        E += -J * spins[i] * spins[j]
    return E


def magnetization(spins):
    """磁化 m = (1/N) Σ σ_i"""
    return sum(spins) / len(spins)
