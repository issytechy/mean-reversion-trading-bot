import pandas as pd


def apply_stop_loss(
    close: pd.Series,
    position: pd.Series,
    stop_loss_pct: float = 0.05,
) -> pd.Series:
    """
    Apply a close-based stop-loss.

    A stop triggered at today's close takes
    effect on the next trading day.

    After stopping out, remain flat until the
    original strategy generates an exit signal.
    """

    if not close.index.equals(position.index):
        raise ValueError("close and position indexes must match.")

    if not 0 < stop_loss_pct < 1:
        raise ValueError("stop_loss_pct must be between 0 and 1.")

    if close.empty:
        raise ValueError("Price data cannot be empty.")

    if close.isna().any() or (close <= 0).any():
        raise ValueError("Prices must be valid and positive.")

    if position.isna().any():
        raise ValueError("Positions cannot contain missing values.")

    if not position.isin([-1, 0, 1]).all():
        raise ValueError("Positions must be -1, 0, or 1.")

    adjusted = pd.Series(0.0, index=position.index)

    entry_price = None
    previous_signal = 0
    stopped_out = False

    for i in range(len(close)):

        price = float(close.iloc[i])
        signal = int(position.iloc[i])

        if signal == 0:
            stopped_out = False
            entry_price = None
            previous_signal = 0
            continue

        if stopped_out:
            previous_signal = signal
            continue

        if signal != previous_signal:
            entry_price = (
                float(close.iloc[i - 1]) if i > 0 else price
            )

        adjusted.iloc[i] = signal

        if signal == 1:
            loss = (price - entry_price) / entry_price
        else:
            loss = (entry_price - price) / entry_price

        if loss <= -stop_loss_pct:
            stopped_out = True

        previous_signal = signal

    return adjusted