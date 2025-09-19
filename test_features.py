"""
basic feature validation tests for the false-positive reduction lab
these are lightweight checks to demonstrate testing discipline.
"""

import pandas as pd
import os

DATA_PATH = "data/transactions_fp.csv"   # matches your saved file

def test_transactions_file_exists():
    """
    check that the transactions dataset has been exported
    """
    assert os.path.exists(DATA_PATH), "transactions_fp.csv not found in /data folder"

def test_amount_z_exists_and_no_nulls():
    """
    check that the engineered feature 'amount_z' is present in transactions_fp.csv
    and that it has no missing values
    """
    df = pd.read_csv(DATA_PATH)
    assert "amount_z" in df.columns, "amount_z column is missing"
    assert df["amount_z"].notna().all(), "amount_z contains null values"

def test_geo_mismatch_is_binary():
    """
    check that 'geo_mismatch' is present and only contains 0/1 values
    """
    df = pd.read_csv(DATA_PATH)
    assert "geo_mismatch" in df.columns, "geo_mismatch column is missing"
    assert set(df["geo_mismatch"].unique()).issubset({0,1}), "geo_mismatch has values outside 0/1"

def test_device_fanout_is_positive():
    """
    check that 'device_fanout' is present and all values are >= 1
    """
    df = pd.read_csv(DATA_PATH)
    assert "device_fanout" in df.columns, "device_fanout column is missing"
    assert (df["device_fanout"] >= 1).all(), "device_fanout has values less than 1"




