import random
import math
from typing import Callable, List, Tuple

def sphere_function(x: List[float]) -> float:
    return sum(xi * xi for xi in x)

def random_vector(bounds: List[Tuple[float, float]]) -> List[float]:
    return [random.uniform(lo, hi) for (lo, hi) in bounds]

def clip_to_bounds(x: List[float], bounds: List[Tuple[float, float]]) -> List[float]:
    return [max(lo, min(xi, hi)) for xi, (lo, hi) in zip(x, bounds)]

def l2_distance(a: List[float], b: List[float]) -> float:
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))

def hill_climbing(func: Callable[[List[float]], float],
                  bounds: List[Tuple[float, float]],
                  iterations: int = 1000,
                  epsilon: float = 1e-6,
                  initial_step: float = 0.1,
                  step_cooling: float = 0.99):
    x = random_vector(bounds)
    fx = func(x)
    step = initial_step
    for _ in range(iterations):
        candidate = [xi + random.gauss(0.0, step) for xi in x]
        candidate = clip_to_bounds(candidate, bounds)
        fc = func(candidate)
        if fc < fx:
            delta_f = fx - fc
            delta_x = l2_distance(candidate, x)
            x, fx = candidate, fc
            if delta_f < epsilon or delta_x < epsilon:
                break
        step *= step_cooling
    return x, fx

def random_local_search(func: Callable[[List[float]], float],
                        bounds: List[Tuple[float, float]],
                        iterations: int = 1000,
                        epsilon: float = 1e-6):
    best_x = random_vector(bounds)
    best_f = func(best_x)
    for _ in range(iterations):
        candidate = random_vector(bounds)
        fc = func(candidate)
        if fc < best_f:
            delta_f = best_f - fc
            delta_x = l2_distance(candidate, best_x)
            best_x, best_f = candidate, fc
            if delta_f < epsilon or delta_x < epsilon:
                break
    return best_x, best_f

def simulated_annealing(func: Callable[[List[float]], float],
                        bounds: List[Tuple[float, float]],
                        iterations: int = 1000,
                        temp: float = 1000.0,
                        cooling_rate: float = 0.95,
                        epsilon: float = 1e-6,
                        neighbor_scale: float = 0.1):
    x = random_vector(bounds)
    fx = func(x)
    T = temp
    for _ in range(iterations):
        if T < epsilon:
            break
        step_std = neighbor_scale * (T / temp)
        candidate = [xi + random.gauss(0.0, step_std) for xi in x]
        candidate = clip_to_bounds(candidate, bounds)
        fc = func(candidate)
        if fc < fx:
            delta_f = fx - fc
            delta_x = l2_distance(candidate, x)
            x, fx = candidate, fc
            if delta_f < epsilon or delta_x < epsilon:
                break
        else:
            accept_prob = math.exp(-(fc - fx) / T)
            if random.random() < accept_prob:
                x, fx = candidate, fc
        T *= cooling_rate
    return x, fx

if __name__ == "__main__":
    random.seed(42)
    bounds = [(-5, 5), (-5, 5)]
    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds, iterations=10_000)
    print("Розв'язок:", hc_solution, "Значення:", hc_value)
    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds, iterations=10_000)
    print("Розв'язок:", rls_solution, "Значення:", rls_value)
    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds, iterations=10_000, temp=1000.0, cooling_rate=0.97)
    print("Розв'язок:", sa_solution, "Значення:", sa_value)
