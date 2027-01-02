"""Step-by-step solution of differential equations."""

from collections.abc import Callable, Sequence

type State = tuple[float, ...]


def runge_kutta(
    slope: Callable[[float, Sequence[float]], Sequence[float]],
    start: Sequence[float],
    *,
    end_time: float,
    steps: int = 600,
) -> list[tuple[float, State]]:
    """Solve x' = slope(t, x) from time 0 with the classic fourth-order method.

    Returns (time, state) pairs.
    """
    state = tuple(start)
    time, step = 0.0, end_time / steps
    solution: list[tuple[float, State]] = [(time, state)]

    def moved(change: Sequence[float], part: float) -> State:
        return tuple(x + part * k for x, k in zip(state, change, strict=True))

    for _ in range(steps):
        k1 = slope(time, state)
        k2 = slope(time + step / 2, moved(k1, step / 2))
        k3 = slope(time + step / 2, moved(k2, step / 2))
        k4 = slope(time + step, moved(k3, step))
        state = tuple(
            x + step / 6 * (a + 2 * b + 2 * c + d)
            for x, a, b, c, d in zip(state, k1, k2, k3, k4, strict=True)
        )
        time += step
        solution.append((time, state))
    return solution
