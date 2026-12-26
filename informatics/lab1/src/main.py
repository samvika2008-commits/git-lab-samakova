import pickle

rivers = [("Волга", 3535, 12), ("Лена", 4400, 16), ("Амур", 2824, 60), ("Дон", 1870, 8)]

with open("rivers.f", "wb") as f:
    pickle.dump(rivers, f)

with open("rivers.f", "rb") as f:
    data = pickle.load(f)

l = sum(long for name, long, depth in data if depth < 50)

print("Общая длина:", l, "км") 