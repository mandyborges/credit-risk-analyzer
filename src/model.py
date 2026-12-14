"""Reproducible educational credit risk model using wholly synthetic data."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score, confusion_matrix, roc_curve, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ['income', 'monthly_debt', 'late_payments']
SEED = 42


def generate_data(n=2000, seed=SEED):
    rng = np.random.default_rng(seed)
    income = rng.integers(1500, 20001, n)
    ratio = rng.uniform(0.02, 0.85, n)
    debt = np.round(income * ratio, 2)
    late = rng.integers(0, 7, n)
    # Arbitrary fictional relationship, not estimated from real borrowers.
    logit = -3.5 + 4.0 * ratio + 0.55 * late
    prob = 1 / (1 + np.exp(-logit))
    target = rng.binomial(1, prob)
    return pd.DataFrame({'income': income, 'monthly_debt': debt,
                         'late_payments': late, 'default': target})


def transform(frame):
    return pd.DataFrame({'debt_to_income': frame['monthly_debt'] / frame['income'],
                         'late_payments': frame['late_payments']}, index=frame.index)


def train():
    data = generate_data()
    X_train, X_test, y_train, y_test = train_test_split(
        transform(data), data['default'], test_size=0.25, random_state=SEED,
        stratify=data['default'])
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=SEED))
    model.fit(X_train, y_train)
    probs = model.predict_proba(X_test)[:, 1]
    pred = (probs >= 0.5).astype(int)
    fpr, tpr, _ = roc_curve(y_test, probs)
    metrics = {'accuracy': accuracy_score(y_test, pred), 'auc': roc_auc_score(y_test, probs),
               'precision': precision_score(y_test, pred, zero_division=0),
               'recall': recall_score(y_test, pred, zero_division=0),
               'matrix': confusion_matrix(y_test, pred, labels=[0, 1]), 'fpr': fpr, 'tpr': tpr,
               'test_n': len(y_test)}
    return model, data, metrics


def simulate(model, income, monthly_debt, late_payments):
    if not (1500 <= income <= 20000 and 0.02 - 1e-10 <= monthly_debt / income <= 0.85 + 1e-10
            and isinstance(late_payments, (int, np.integer)) and 0 <= late_payments <= 6):
        raise ValueError('Use synthetic values within the training range.')
    row = pd.DataFrame([dict(income=income, monthly_debt=monthly_debt, late_payments=late_payments)])
    return float(model.predict_proba(transform(row))[0, 1])
