import pandas as pd
import numpy as np
import pytest

from src.financial_inclusion.config import RANDOM_STATE


@pytest.fixture
def sample_train_data():
    rng = np.random.RandomState(RANDOM_STATE)
    n = 100
    df = pd.DataFrame({
        "unique_id": [f"id_{i}" for i in range(n)],
        "country": rng.choice(["Kenya", "Rwanda", "Tanzania", "Uganda", "South Africa"], size=n),
        "year": rng.choice([2016, 2017, 2018], size=n),
        "location_type": rng.choice(["Rural", "Urban"], size=n),
        "age_of_respondent": rng.randint(18, 80, size=n),
        "gender_of_respondent": rng.choice(["Male", "Female"], size=n),
        "household_size": rng.randint(1, 10, size=n),
        "relationship_with_head": rng.choice(["Head", "Spouse", "Child", "Other"], size=n),
        "education_level": rng.choice(["No formal", "Primary", "Secondary", "Vocational", "Tertiary", "Other"], size=n),
        "job_type": rng.choice([f"job_{i}" for i in range(12)], size=n),
        "marital_status": rng.choice(["Single", "Married", "Widowed", "Divorced", "Separated"], size=n),
        "cellphone_access": rng.choice([0, 1], size=n),
        "has_mobile_money": rng.choice([0, 1], size=n),
        "has_internet_access": rng.choice([0, 1], size=n),
        "bank_account": rng.choice([0, 1], size=n),
    })
    return df


@pytest.fixture
def sample_test_data():
    rng = np.random.RandomState(RANDOM_STATE)
    n = 30
    df = pd.DataFrame({
        "unique_id": [f"test_id_{i}" for i in range(n)],
        "country": rng.choice(["Kenya", "Rwanda", "Tanzania", "Uganda", "South Africa"], size=n),
        "year": rng.choice([2016, 2017, 2018], size=n),
        "location_type": rng.choice(["Rural", "Urban"], size=n),
        "age_of_respondent": rng.randint(18, 80, size=n),
        "gender_of_respondent": rng.choice(["Male", "Female"], size=n),
        "household_size": rng.randint(1, 10, size=n),
        "relationship_with_head": rng.choice(["Head", "Spouse", "Child", "Other"], size=n),
        "education_level": rng.choice(["No formal", "Primary", "Secondary", "Vocational", "Tertiary", "Other"], size=n),
        "job_type": rng.choice([f"job_{i}" for i in range(12)], size=n),
        "marital_status": rng.choice(["Single", "Married", "Widowed", "Divorced", "Separated"], size=n),
        "cellphone_access": rng.choice([0, 1], size=n),
        "has_mobile_money": rng.choice([0, 1], size=n),
        "has_internet_access": rng.choice([0, 1], size=n),
    })
    return df


@pytest.fixture
def trained_model_lr(sample_train_data):
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import train_test_split

    X = sample_train_data.drop(columns=["bank_account", "unique_id"])
    # Simple numeric-only baseline for fixture
    X_numeric = X.select_dtypes(include=["int64", "float64"]).fillna(0)
    y = sample_train_data["bank_account"]
    X_train, X_val, y_train, y_val = train_test_split(X_numeric, y, test_size=0.2, random_state=RANDOM_STATE)
    model = LogisticRegression(random_state=RANDOM_STATE, max_iter=200)
    model.fit(X_train, y_train)
    return model
