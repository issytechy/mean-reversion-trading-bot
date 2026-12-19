from pathlib import Path
import pandas as pd

def load_price_data(path: str | Path) -> pd.DataFrame:
    """Load and validate a CSV containing date and close columns."""
    frame = pd.read_csv(path)
    required = {"date", "close"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing required CSV columns: {sorted(missing)}")

    frame = frame.loc[:, ["date", "close"]].copy()
    frame["date"] = pd.to_datetime(frame["date"], errors="coerce", utc=True)
    frame["close"] = pd.to_numeric(frame["close"], errors="coerce")
    frame = frame.dropna().sort_values("date").drop_duplicates("date")
    if frame.empty:
        raise ValueError("No valid price rows found.")
    if (frame["close"] <= 0).any():
        raise ValueError("Close prices must be positive.")
    return frame.set_index("date")
