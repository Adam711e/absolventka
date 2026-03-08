from sklearn.model_selection import train_test_split
import numpy as np
import random
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import qsharp

def create_individual(bias):
    result = qsharp.eval(f"QuantumEA.GenerateIndividual({bias})") 
    np_result = np.array([1 if r == qsharp.Result.One else 0 for r in result], dtype=int)
    return (np_result)

def lr_eval(X_train, X_test, y_train, y_test, vector_mask):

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

def born_a_child(first_chromozome, second_chromozome, lm=0.02):
    child = first_chromozome.copy()

    mask = np.random.rand(len(first_chromozome)) < 0.5
    child = np.where(mask, first_chromozome, second_chromozome)

    mutation_mask = np.random.rand(len(child)) < lm
    child[mutation_mask] = 1 - child[mutation_mask]  # flip bits

    return child

def evolution_algorithm_quantum (X, y):
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    current_generation = []

    current_bias = 0.01
    qsharp.init(project_root="..")
    for i in range(10):
        current_generation.append(create_individual(current_bias))
        current_bias += 0.03

    current_generation_fitness = []
    for i in range (10):
        fitness = lr_eval(X_train, X_test, y_train, y_test, current_generation[i])
        current_generation_fitness.append(fitness)

    g = 10
    print ("--------")
    for generation in range (g):
        print(f"Generation {generation} - Best fitness: {max(current_generation_fitness):.8f}")

        next_gen = []
        next_gen_fitness = []

        fitness_array = np.array(current_generation_fitness)

        # get rank of each individual (0=worst)
        would_sort = np.argsort(fitness_array)
        ranks = np.argsort(would_sort)

        # donvert ranks into probabilities
        probs = np.exp(ranks) / np.sum(np.exp(ranks))

        # cumulative probabilities for roulette
        current_lines = np.cumsum(probs)

        #spin the roulette
        for i in range (9):
            idx = np.searchsorted(current_lines, random.random())
            first_individuum = current_generation[idx]
            idx = np.searchsorted(current_lines, random.random())
            second_individuum = current_generation[idx]

            child = born_a_child(first_individuum, second_individuum)
            next_gen.append(child)
            its_fitness = lr_eval(X_train, X_test, y_train, y_test, child)
            next_gen_fitness.append(its_fitness)
        
        next_gen.append(current_generation[would_sort[9]])
        next_gen_fitness.append(current_generation_fitness[would_sort[9]])
        current_generation = next_gen
        current_generation_fitness = next_gen_fitness

    max_value = max(current_generation_fitness)
    print(f"Best fitness after {g} generations: {max_value:.8f}")
    print ("--------")
    max_index = current_generation_fitness.index(max_value)
    best_mask = current_generation[max_index]
    X_selected = X[:, best_mask.astype(bool)]
    return (X_selected)
    
    