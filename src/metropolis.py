import random
import math


def metropolis_step(spins, beta, J=1.0):
    """
    メトロポリス法による 1 スピンフリップ更新
    """
    N = len(spins)
    i = random.randrange(N)

    left = spins[(i - 1) % N]
    right = spins[(i + 1) % N]
    sigma = spins[i]

    # ΔE = 2 J σ_i (σ_{i-1} + σ_{i+1})
    dE = 2 * J * sigma * (left + right)

    if dE <= 0:
        spins[i] = -sigma
    else:
        if random.random() < math.exp(-beta * dE):
            spins[i] = -sigma
