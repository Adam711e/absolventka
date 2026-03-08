from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import numpy as np
from joblib import Parallel, delayed
import warnings
import qsharp

def create_individual(bias):
    result = qsharp.eval(f"QuantumEA.GenerateIndividual({bias})") 
    np_result = np.array([1 if r == qsharp.Result.One else 0 for r in result], dtype=int)
    return (np_result)

# Fitness evaluation
def lr_eval(X_train, X_test, y_train, y_test, vector_mask):
    warnings.filterwarnings("ignore")
    X_train_selected = X_train[:, vector_mask.astype(bool)]
    X_test_selected = X_test[:, vector_mask.astype(bool)]
    
    if X_train_selected.shape[1] == 0:
        return 0  # no features selected
    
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

# One-point crossover with mutation
def born_a_child(parent1, parent2, mutation_rate):
    child = parent1.copy()
    
    # One-point crossover
    point = np.random.randint(1, len(parent1))
    child[:point] = parent1[:point]
    child[point:] = parent2[point:]
    
    # Mutation
    mutation_mask = np.random.rand(len(child)) < mutation_rate
    child[mutation_mask] = 1 - child[mutation_mask]
    
    return child

# Tournament selection
def tournament_selection(population, fitness, k=3):
    selected_idx = np.random.choice(len(population), k)
    best_idx = selected_idx[np.argmax([fitness[i] for i in selected_idx])]
    return population[best_idx]

# Main evolutionary algorithm
def evolution_algorithm_two_quantum (X, y, population_size=30, generations=20, elite_fraction=0.1):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    
    population = []
    step = 0.2 / population_size
    current_bias = 0.01
    qsharp.init(project_root="..")
    for i in range(population_size):
        population.append(create_individual(current_bias))
        current_bias += step
    
    # Evaluate fitness in parallel
    fitness = Parallel(n_jobs=-1)(
        delayed(lr_eval)(X_train, X_test, y_train, y_test, ind) for ind in population
    )
    
    n_elite = max(1, int(elite_fraction * population_size))

    print ("--------")
    for gen in range(generations):
        # Sort population by fitness
        sorted_idx = np.argsort(fitness)[::-1]
        population = [population[i] for i in sorted_idx]
        fitness = [fitness[i] for i in sorted_idx]
        
        print(f"Generation {gen} - Best fitness: {fitness[0]:.8f}")
        
        next_population = population[:n_elite]  # keep elites
        
        # Dynamic mutation rate
        mutation_rate = max(0.01, 0.05 * (1 - gen / generations))
        
        # Generate children
        while len(next_population) < population_size:
            parent1 = tournament_selection(population, fitness, k=3)
            parent2 = tournament_selection(population, fitness, k=3)
            child = born_a_child(parent1, parent2, mutation_rate)
            next_population.append(child)
        
        # Evaluate new population fitness in parallel
        fitness = Parallel(n_jobs=-1)(
            delayed(lr_eval)(X_train, X_test, y_train, y_test, ind) for ind in next_population
        )
        
        population = next_population
    
    # Return best feature mask and selected features
    best_idx = np.argmax(fitness)
    best_mask = population[best_idx]
    X_selected = X[:, best_mask.astype(bool)]
    
    print(f"Best fitness after {generations} generations: {fitness[best_idx]:.8f}")
    print ("--------")
    return X_selected
