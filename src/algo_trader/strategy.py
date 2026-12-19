import pandas as pd

def mean_reversion_positions(
    close: pd.Series,
    lookback: int = 20,
    entry_z: float = 1.5,
    exit_z: float = 0.25,
    mode: str = "long_only",
) -> pd.DataFrame:
    """
    Generate close-derived mean-reversion positions.

    Position values: 1 = long, 0 = flat, -1 = short.
    The returned `position` is shifted one bar for next-bar execution.
    """
    if lookback < 2:
        raise ValueError("lookback must be at least 2")
    if entry_z <= exit_z or exit_z < 0:
        raise ValueError("Require entry_z > exit_z >= 0")
    if mode not in {"long_only", "long_short"}:
        raise ValueError("mode must be 'long_only' or 'long_short'")

    rolling_mean = close.rolling(lookback, min_periods=lookback).mean()
    rolling_std = close.rolling(lookback, min_periods=lookback).std(ddof=0)
    z = (close - rolling_mean) / rolling_std.replace(0, float("nan"))

    raw = []
    state = 0
    for value in z:
        if pd.isna(value):
            raw.append(0)
            continue
        if state == 0:
            if value <= -entry_z:
                state = 1
            elif mode == "long_short" and value >= entry_z:
                state = -1
        elif state == 1 and value >= -exit_z:
            state = 0
        elif state == -1 and value <= exit_z:
            state = 0
        raw.append(state)

    result = pd.DataFrame({"z_score": z, "raw_position": raw}, index=close.index)
    # A signal calculated from today's close can only be acted on next bar.
    result["position"] = result["raw_position"].shift(1).fillna(0).astype(int)
    return result
