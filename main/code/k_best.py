from sklearn.feature_selection import SelectKBest, f_classif

def k_best_feature_sel(X_meth, y, k):
    selector_meth = SelectKBest(f_classif, k=k)
    X_meth_sel = selector_meth.fit_transform(X_meth, y)
    return X_meth_sel
