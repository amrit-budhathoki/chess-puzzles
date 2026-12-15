# Title: Eight Queens via Genetic Algorithm with Mutation and Selection

# The eight queens puzzle asks: place 8 queens on a chessboard so none attack each other.
# This solution uses a genetic algorithm: evolve a population of random placements,
# selecting fitter individuals (fewer conflicts) and mutating them.
# We verify the approach works by checking solutions are truly conflict-free.

import random

def count_conflicts(queens):
    """Count pairs of queens that attack each other."""
    conflicts = 0
    for i in range(len(queens)):
        for j in range(i + 1, len(queens)):
            # Same row: shouldn't happen with our encoding
            # Same column: queens[i] == queens[j]
            if queens[i] == queens[j]:
                conflicts += 1
            # Same diagonal
            elif abs(i - j) == abs(queens[i] - queens[j]):
                conflicts += 1
    return conflicts

def mutate(queens, mutation_rate=0.3):
    """Return a mutated copy of queens."""
    child = queens[:]
    for i in range(len(child)):
        if random.random() < mutation_rate:
            child[i] = random.randint(0, len(child) - 1)
    return child

def genetic_algorithm(n=8, population_size=100, max_generations=1000):
    """Solve n-queens using genetic algorithm."""
    # Initialize population
    population = [[random.randint(0, n - 1) for _ in range(n)] 
                  for _ in range(population_size)]
    
    for generation in range(max_generations):
        # Evaluate fitness (lower conflicts = better)
        fitness = [(count_conflicts(ind), ind) for ind in population]
        fitness.sort()
        
        # Check if we found a solution
        if fitness[0][0] == 0:
            return fitness[0][1], generation
        
        # Keep best half, breed and mutate
        survivors = [ind for _, ind in fitness[:population_size // 2]]
        population = survivors[:]
        while len(population) < population_size:
            parent = random.choice(survivors)
            child = mutate(parent)
            population.append(child)
    
    return None, max_generations

def draw_board(queens):
    """Draw the board with queens."""
    n = len(queens)
    for row in range(n):
        line = ""
        for col in range(n):
            if queens[col] == row:
                line += "Q "
            else:
                line += ". "
        print(line)
    print()

def verify_solution(queens):
    """Verify a solution is valid."""
    return count_conflicts(queens) == 0

# Run the algorithm multiple times until we get a solution
print("Eight Queens via Genetic Algorithm")
print("=" * 40)

solution = None
attempts = 0
while solution is None:
    attempts += 1
    solution, gen = genetic_algorithm(n=8, population_size=100, max_generations=2000)
    if attempts > 10:
        print("Failed to find solution after 10 attempts")
        break

if solution:
    print(f"Found solution in {attempts} attempt(s), generation {gen}")
    print(f"Conflicts: {count_conflicts(solution)}")
    print(f"Valid: {verify_solution(solution)}\n")
    draw_board(solution)
    print("Queen positions (column -> row):")
    print(solution)
else:
    print("No solution found")
