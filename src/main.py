from ising import initial_spins, magnetization, energy
from metropolis import metropolis_step
from schedule import linear_schedule


def run_simulation():
    N = 50  # スピン数
    J = 1.0
    steps = 5000

    # アニーリング温度
    T_start = 5.0
    T_end = 0.1

    spins = initial_spins(N)

    print("=== 1D Ising Model Simulation (Metropolis + SA) ===")
    print(f"N={N}, steps={steps}")

    for t in range(steps):
        T = linear_schedule(t, steps, T_start, T_end)
        beta = 1.0 / T

        # 1 Monte Carlo Step per Spin (MCS)
        for _ in range(N):
            metropolis_step(spins, beta, J)

        # ログ表示（10ステップごと）
        if t % 200 == 0:
            m = magnetization(spins)
            E = energy(spins)
            print(f"step={t:4d}, T={T:.3f}, E={E:.2f}, m={m:.2f}")

    print("\n=== 最終状態 ===")
    print("Energy:", energy(spins))
    print("Magnetization:", magnetization(spins))


if __name__ == "__main__":
    run_simulation()
