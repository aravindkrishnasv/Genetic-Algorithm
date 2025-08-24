from deap import base
from deap import creator
from deap import tools
import random
import matplotlib.pyplot as plt
import seaborn as sns

# problem constants:
ONE_MAX_LENGTH = 100  # length of bit string to be optimized
POPULATION_SIZE = 200
P_CROSSOVER = 0.9  # probability for crossover
P_MUTATION = 0.1   # probability for mutating an individual
MAX_GENERATIONS = 50


# set the random seed:
# RANDOM_SEED = 42
# random.seed(RANDOM_SEED)

toolbox = base.Toolbox()

# create an operator that randomly returns 0 or 1:
toolbox.register("zeroOrOne", random.randint, 0, 1)

# define a single objective, maximizing fitness strategy:
creator.create("FitnessMax", base.Fitness, weights=(1.0,))

# create the Individual class based on list:
creator.create("Individual", list, fitness=creator.FitnessMax)
#creator.create("Individual", array.array, typecode='b', fitness=creator.FitnessMax)

# create the individual operator to fill up an Individual instance:
toolbox.register("individualCreator", tools.initRepeat, creator.Individual, toolbox.zeroOrOne, ONE_MAX_LENGTH)

# create the population operator to generate a list of individuals:
toolbox.register("populationCreator", tools.initRepeat, list, toolbox.individualCreator)


# fitness calculation:
# compute the number of '1's in the individual
def oneMaxFitness(individual):
   return sum(individual),  # return a tuple


toolbox.register("evaluate", oneMaxFitness)

# genetic operators:

# Tournament selection with tournament size of 3:
toolbox.register("select", tools.selTournament, tournsize=3)

# Single-point crossover:
toolbox.register("mate", tools.cxOnePoint)

# Flip-bit mutation:
# indpb: Independent probability for each attribute to be flipped
toolbox.register("mutate", tools.mutFlipBit, indpb=1.0/ONE_MAX_LENGTH)


# Genetic Algorithm flow:
def main():

   # create initial population (generation 0):
   population = toolbox.populationCreator(n=POPULATION_SIZE)
   generationCounter = 0

   # calculate fitness tuple for each individual in the population:
   fitnessValues = list(map(toolbox.evaluate, population))
   # fitnessValues = list(map(oneMaxFitness, population))  #this works as well
   for individual, fitnessValue in zip(population, fitnessValues):
      individual.fitness.values = fitnessValue

   # extract fitness values from all individuals in population:
   fitnessValues = [individual.fitness.values[0] for individual in population]

   # initialize statistics accumulators:
   maxFitnessValues = []
   meanFitnessValues = []

   # main evolutionary loop:
   while max(fitnessValues) < ONE_MAX_LENGTH and generationCounter < MAX_GENERATIONS:
      # update counter:
      generationCounter = generationCounter + 1

      # apply the selection operator, to select the next generation's individuals:
      # offspring = toolbox.select(population, len(population))
      # # clone the selected individuals:
      # offspring = list(map(toolbox.clone, offspring))

      selected_offspring = toolbox.select(population, len(population))
      cloned_offspring = list(map(toolbox.clone, selected_offspring))


      # apply the crossover operator to pairs of offspring:
      for child1, child2 in zip(cloned_offspring[::2], cloned_offspring[1::2]):
         if random.random() < P_CROSSOVER:
               toolbox.mate(child1, child2)
               del child1.fitness.values
               del child2.fitness.values

      for mutant in cloned_offspring:
         if random.random() < P_MUTATION:
               toolbox.mutate(mutant)
               del mutant.fitness.values

      # calculate fitness for the individuals with no previous calculated fitness value:
      freshIndividuals = [ind for ind in cloned_offspring if not ind.fitness.valid]
      freshFitnessValues = list(map(toolbox.evaluate, freshIndividuals))
      for individual, fitnessValue in zip(freshIndividuals, freshFitnessValues):
         individual.fitness.values = fitnessValue

      # replace the current population with the offspring:
      population[:] = cloned_offspring

      # collect fitnessValues into a list, update statistics and print:
      fitnessValues = [ind.fitness.values[0] for ind in population]

      maxFitness = max(fitnessValues)
      meanFitness = sum(fitnessValues) / len(population)
      maxFitnessValues.append(maxFitness)
      meanFitnessValues.append(meanFitness)
      print("- Generation {}: Max Fitness = {}, Avg Fitness = {}".format(generationCounter, maxFitness, meanFitness))

      # find and print best individual:
      best_index = fitnessValues.index(max(fitnessValues))
      print("Best Individual = ", *population[best_index], "\n")

   # Genetic Algorithm is done - plot statistics:
   sns.set_style("whitegrid")
   plt.plot(maxFitnessValues, color='red')
   plt.plot(meanFitnessValues, color='green')
   plt.xlabel('Generation')
   plt.ylabel('Max / Average Fitness')
   plt.title('Max and Average Fitness over Generations')
   plt.show()


if __name__ == '__main__':
   main()


# from deap import base
# from deap import creator
# from deap import tools
# import random
# import matplotlib.pyplot as plt
# import seaborn as sns

# # problem constants:
# ONE_MAX_LENGTH = 100  # length of bit string to be optimized
# POPULATION_SIZE = 200
# P_CROSSOVER = 0.9  # probability for crossover
# P_MUTATION = 0.1   # probability for mutating an individual
# MAX_GENERATIONS = 50
# N_RUNS = 5  # Number of runs to perform

# toolbox = base.Toolbox()

# # create an operator that randomly returns 0 or 1:
# toolbox.register("zeroOrOne", random.randint, 0, 1)

# # define a single objective, maximizing fitness strategy:
# creator.create("FitnessMax", base.Fitness, weights=(1.0,))

# # create the Individual class based on list:
# creator.create("Individual", list, fitness=creator.FitnessMax)

# # create the individual operator to fill up an Individual instance:
# toolbox.register("individualCreator", tools.initRepeat, creator.Individual, toolbox.zeroOrOne, ONE_MAX_LENGTH)

# # create the population operator to generate a list of individuals:
# toolbox.register("populationCreator", tools.initRepeat, list, toolbox.individualCreator)

# # fitness calculation:
# # compute the number of '1's in the individual
# def oneMaxFitness(individual):
#    return sum(individual),  # return a tuple

# toolbox.register("evaluate", oneMaxFitness)

# # genetic operators:
# toolbox.register("select", tools.selTournament, tournsize=3)
# toolbox.register("mate", tools.cxOnePoint)
# toolbox.register("mutate", tools.mutFlipBit, indpb=1.0/ONE_MAX_LENGTH)

# # Genetic Algorithm flow:
# def run_ga():
#    # create initial population (generation 0):
#    population = toolbox.populationCreator(n=POPULATION_SIZE)
#    generationCounter = 0

#    # calculate fitness tuple for each individual in the population:
#    fitnessValues = list(map(toolbox.evaluate, population))
#    for individual, fitnessValue in zip(population, fitnessValues):
#       individual.fitness.values = fitnessValue

#    # extract fitness values from all individuals in population:
#    fitnessValues = [individual.fitness.values[0] for individual in population]

#    # initialize statistics accumulators:
#    maxFitnessValues = []
#    meanFitnessValues = []

#    # main evolutionary loop:
#    while max(fitnessValues) < ONE_MAX_LENGTH and generationCounter < MAX_GENERATIONS:
#       # update counter:
#       generationCounter += 1

#       selected_offspring = toolbox.select(population, len(population))
#       cloned_offspring = list(map(toolbox.clone, selected_offspring))

#       # apply the crossover operator to pairs of offspring:
#       for child1, child2 in zip(cloned_offspring[::2], cloned_offspring[1::2]):
#          if random.random() < P_CROSSOVER:
#                toolbox.mate(child1, child2)
#                del child1.fitness.values
#                del child2.fitness.values

#       for mutant in cloned_offspring:
#          if random.random() < P_MUTATION:
#                toolbox.mutate(mutant)
#                del mutant.fitness.values

#       # calculate fitness for the individuals with no previous calculated fitness value:
#       freshIndividuals = [ind for ind in cloned_offspring if not ind.fitness.valid]
#       freshFitnessValues = list(map(toolbox.evaluate, freshIndividuals))
#       for individual, fitnessValue in zip(freshIndividuals, freshFitnessValues):
#          individual.fitness.values = fitnessValue

#       # replace the current population with the offspring:
#       population[:] = cloned_offspring

#       # collect fitnessValues into a list, update statistics and print:
#       fitnessValues = [individual.fitness.values[0] for individual in population]

#       maxFitness = max(fitnessValues)
#       meanFitness = sum(fitnessValues) / len(population)
#       maxFitnessValues.append(maxFitness)
#       meanFitnessValues.append(meanFitness)

#    return maxFitnessValues, meanFitnessValues

# def main():
#    all_max_fitness_values = []
#    all_mean_fitness_values = []

#    for run in range(N_RUNS):
#       print(f"Run {run+1} started...")
#       maxFitnessValues, meanFitnessValues = run_ga()
#       all_max_fitness_values.append(maxFitnessValues)
#       all_mean_fitness_values.append(meanFitnessValues)
#       print(f"Run {run+1} completed.")

#    # Plotting fitness values for multiple runs
#    plt.figure(figsize=(10, 6))
#    for run in range(N_RUNS):
#       plt.plot(all_max_fitness_values[run], label=f"Run {run+1}")

#    plt.xlabel("Generation")
#    plt.ylabel("Max Fitness Value")
#    plt.title("Max Fitness Value per Generation for Multiple Runs")
#    plt.legend()
#    plt.show()

# if __name__ == "__main__":
#    main()