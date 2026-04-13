import pandas as pd

# test load (PASS)
def test_load_data():
    df = pd.read_csv("data/train.csv")
    assert not df.empty


# test missing values handled (PASS)
def test_no_missing_after_cleaning():
    df = pd.read_csv("data/train.csv")

    # same cleaning as eda.py
    df['Age'] = df['Age'].fillna(df['Age'].median())
    df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])
    df = df.drop('Cabin', axis=1)

    assert df.isnull().sum().sum() == 0


# FAIL test (intentionally wrong)
def test_fail_example():
    df = pd.read_csv("data/train.csv")
    assert df.shape[0] == 0  # this should fail