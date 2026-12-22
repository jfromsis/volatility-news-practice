import pandas as pd
import pytest

from src.practice_utils import add_abs_return, daily_headline_counts


def test_counts_per_date():
    news = pd.DataFrame({"news_date": ["2020-01-02", "2020-01-02", "2020-01-03"]})
    result = daily_headline_counts(news)
    assert result.tolist() == [2, 1]


def test_counts_empty_input():
    news = pd.DataFrame({"news_date": []})
    assert daily_headline_counts(news).empty


def test_abs_return_values():
    prices = pd.DataFrame({"Close": [100, 110, 99]})
    result = add_abs_return(prices)["abs_return"]
    assert pd.isna(result.iloc[0])
    assert result.iloc[1] == pytest.approx(0.10)
    assert result.iloc[2] == pytest.approx(0.10)


def test_abs_return_does_not_modify_original():
    prices = pd.DataFrame({"Close": [100, 110]})
    add_abs_return(prices)
    assert "abs_return" not in prices.columns
