import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import cross_val_predict, StratifiedKFold
from sklearn.metrics import precision_score, recall_score, f1_score



df = pd.read_csv("../data/raw/dog_adoption_master.csv")

size_order = {'small': 0, 'medium': 1, 'large': 2, 'xlarge': 3}
medical_order = {'none': 0, 'minor': 1, 'chronic': 2}

df['size'] = df['size'].map(size_order)
df['medical_needs'] = df['medical_needs'].map(medical_order)

# Safety check: .map() turns any unexpected/misspelled value into NaN
assert df['size'].notna().all(), "unexpected value in size"
assert df['medical_needs'].notna().all(), "unexpected value in medical_needs"

onehot_cols = ['breed_group', 'intake_type', 'home_type']
df = pd.get_dummies(df, columns=onehot_cols, drop_first=False, dtype=int) #for logistic regression drop_first=True

drop_cols = ['adoption_id','return_reason','days_to_return']
df = df.drop(drop_cols,axis=1)