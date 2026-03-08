import os
from data_loading import *
from k_best import *
from biomarkers import *
from logistic_regression import *
from evolution import evolution_algorithm
from quantum import evolution_algorithm_quantum
from evolution2 import evolution_algorithm_two
from quantum2 import evolution_algorithm_two_quantum
from sklearn.model_selection import train_test_split
import time
import warnings

if all(os.path.exists(f) for f in ['../data/processed/X_meth.npy', '../data/processed/y_labels.npy', '../data/processed/gene_names.npy']) == False:
    build_and_save_matrices()

X_meth, y, gene_names = load_created()
warnings.filterwarnings("ignore")

X_meth_sel = k_best_feature_sel (X_meth, y, 100)
X_train, X_test, y_train, y_test = train_test_split(X_meth_sel, y, test_size=0.2, stratify=y, random_state=42)
print(f"accuracy after K best selection: {logistic_regression (X_train, X_test, y_train, y_test)}")

start_time = time.time()
X_meth_sel = evolution_algorithm (X_meth, y)
X_train, X_test, y_train, y_test = train_test_split(X_meth_sel, y, test_size=0.2, stratify=y, random_state=42)
print(f"accuracy after evolutionary algorithm: {logistic_regression (X_train, X_test, y_train, y_test)}")
end_time = time.time()
print (f"{end_time - start_time} s")

start_time = time.time()
X_meth_sel = evolution_algorithm_quantum (X_meth, y)
X_train, X_test, y_train, y_test = train_test_split(X_meth_sel, y, test_size=0.2, stratify=y, random_state=42)
print(f"accuracy after quantum evolutionary algorithm: {logistic_regression (X_train, X_test, y_train, y_test)}")
end_time = time.time()
print (f"{end_time - start_time} s")

start_time = time.time()
X_meth_sel = evolution_algorithm_two (X_meth, y)
X_train, X_test, y_train, y_test = train_test_split(X_meth_sel, y, test_size=0.2, stratify=y, random_state=42)
print(f"accuracy after evolutionary algorithm two: {logistic_regression (X_train, X_test, y_train, y_test)}")
end_time = time.time()
print (f"{end_time - start_time} s")

start_time = time.time()
X_meth_sel = evolution_algorithm_two_quantum (X_meth, y)
X_train, X_test, y_train, y_test = train_test_split(X_meth_sel, y, test_size=0.2, stratify=y, random_state=42)
print(f"accuracy after quantum evolutionary algorithm two: {logistic_regression (X_train, X_test, y_train, y_test)}")
end_time = time.time()
print (f"{end_time - start_time} s")

print("--------")
biomarkers (X_meth, y, gene_names)