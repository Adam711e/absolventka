from skfeature.function.similarity_based import fisher_score # type: ignore
import pandas as pd
import numpy as np

def biomarkers(X_meth, y, gene_names):
    ranking = fisher_score.fisher_score(X_meth, y, mode='rank')
    top_idx = ranking[:100]
    results = []
    for idx in top_idx:
        means = [X_meth[y == c, idx].mean() for c in np.unique(y)]
        max_class = np.argmax(means)
        min_class = np.argmin(means)
        diff = means[max_class] - means[min_class]
        results.append({
            "gene": gene_names[idx],
            "Means": means,
            "Max_class": max_class,
            "Min_class": min_class,
            "Diff": diff
        })

    pd.set_option('display.max_colwidth', None)
    pd.set_option('display.max_rows', 100) 
    df = pd.DataFrame(results)
    print(df)