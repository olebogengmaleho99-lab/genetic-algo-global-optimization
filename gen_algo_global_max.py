import numpy as np

f = lambda x: x*np.sin(x)

def init_pop(pop_size):
    pop = []
    for i in range(pop_size):
        pop.append(np.random.randint(0, 10))
    return pop

def create_chromosomes(pop):
    chromosomes = []
    for i in range(len(pop)):
        chromosomes.append(f"{pop[i]:04b}")
    return chromosomes

def fitness(f,chromosomes):
    scores = []
    for i in range(len(chromosomes)):
        bits = chromosomes[i]
        x = decode_binary(bits)
        scores.append(f(x))
    return scores, chromosomes

def select_elite_parents(scores,chromosomes):
    x = np.argmax(scores)
    parent1 = chromosomes[x]
    del chromosomes[x]
    del scores[x]
    y = np.argmax(scores)
    parent2 = chromosomes[y]
    return parent1, parent2

def crossover(parent1,parent2):
    child1 = parent1[:2] + parent2[2:]
    child2 = parent1[2:] + parent2[:2]
    return child1, child2     

def mutate(child):
    mutant = ""
    if np.random.rand() < 0.3: 
       if child[2] == "0":
          mutant = child[:2] + "1" + child[3]
       else:
           mutant = child[:2] + "0" + child[3]
    else:
        mutant = child           
    return mutant

def decode_binary(bits):
    
    return int(bits[0])*(2 ** 3) + int(bits[1])*(2 ** 2) + int(bits[2])*(2 ** 1) + int(bits[3]*(2 ** 0))

initial_pop = init_pop(4)
chromosomes = create_chromosomes(initial_pop)
generations = 0
while(generations < 50):
      scores, chromosomes = fitness(f, chromosomes) 
      parent1, parent2 = select_elite_parents(scores, chromosomes)
      child1, child2 = crossover(parent1, parent2)
      mutated_child1 = mutate(child1)
      mutated_child2 = mutate(child2)
      chromosomes = [parent1,parent2,mutated_child1,mutated_child2]
      generations += 1

print(chromosomes)
solutions = [decode_binary(chromosomes[0]), decode_binary(chromosomes[1]), decode_binary(chromosomes[2]), decode_binary(chromosomes[3])]
print(solutions)   






