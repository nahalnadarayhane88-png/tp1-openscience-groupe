
import csv
from collections import defaultdict

data = defaultdict(list)

with open("data/data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        time = int(row["temps_h"])
        population = float(row["population_relative"])
        data[time].append(population)

print("Résultats de la croissance bactérienne")

for time in sorted(data):
    average = sum(data[time]) / len(data[time])
    print(f"Temps : {time} h | Moyenne : {average:.3f}")
