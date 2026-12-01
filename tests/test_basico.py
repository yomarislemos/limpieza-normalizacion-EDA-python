import pandas as pd


def test_dataframe_no_vacio():
    df = pd.DataFrame({"a": [1, 2, 3]})
    assert not df.empty


def test_suma_columna():
    df = pd.DataFrame({"a": [1, 2, 3]})
    assert df["a"].sum() == 6
