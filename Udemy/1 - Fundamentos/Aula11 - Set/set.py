filmsSet = {"Inception", "Pulp Fiction", "Justice League"}

print(type(filmsSet))
print(len(filmsSet))
print(filmsSet)

exampleSet = {"Inception", 1, True, 8.45} # 1 e True são considerados o mesmo valor.
filmsSet.update(exampleSet)

print(filmsSet)

filmsSet.remove(1)
filmsSet.remove(8.45)

print('-'*50)
print(filmsSet)
print('-'*50)