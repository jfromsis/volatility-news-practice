import pandas as pd


def daily_headline_counts(news: pd.DataFrame, date_col: str = "news_date") -> pd.Series:
    """Number of headlines per date."""
    return news.groupby(date_col).size().rename("headlines")


def add_abs_return(prices: pd.DataFrame, close_col: str = "Close") -> pd.DataFrame:
    """Return a copy of prices with an 'abs_return' column (absolute daily % change)."""
    out = prices.copy()
    out["abs_return"] = out[close_col].pct_change().abs()
    return out
