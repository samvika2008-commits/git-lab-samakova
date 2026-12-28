import pickle

def save_rivers(filename, data):
    with open(filename, "wb") as f:
        pickle.dump(data, f)

def load_rivers(filename):
    with open(filename, "rb") as f:
        return pickle.load(f)

def main():
    rivers = [
        ("Волга", 3535, 12),
        ("Лена", 4400, 16),
        ("Амур", 2824, 60),
        ("Дон", 1870, 8),
    ]

    save_rivers("rivers.f", rivers)
    data = load_rivers("rivers.f")

    shallow = [r for r in data if r[2] < 50]
    total_length = sum(r[1] for r in shallow)

    print("Общая длина:", total_length, "км")
    print("Количество рек с глубиной < 50 км:", len(shallow))

if __name__ == "__main__":
    main()