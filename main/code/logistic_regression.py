from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

def logistic_regression (X_train, X_test, y_train, y_test, vector_mask=None):
    if vector_mask is None:
        X_train_selected = X_train
        X_test_selected = X_test
    else:
        X_train_selected = X_train[:, vector_mask.astype(bool)]
        X_test_selected = X_test[:, vector_mask.astype(bool)]
    
    clf = LogisticRegression(
        solver='saga',
        max_iter=20,
        multi_class="ovr",
        C=1.0,
        random_state=42
    )
    clf.fit(X_train_selected, y_train)
    y_pred = clf.predict(X_test_selected)
    return accuracy_score(y_test, y_pred)
