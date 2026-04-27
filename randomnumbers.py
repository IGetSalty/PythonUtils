import random

def generate_random_numbers(filename, count=1000000, lower=0, upper=10000):
    with open(filename, "w") as file:
        for _ in range(count):
            number = random.randint(lower, upper)
            file.write(f"{number}\n")

if __name__ == "__main__":
    generate_random_numbers("random_data.txt")
    print("File 'random_numbers.txt' with 10,000 random integers has been created.")