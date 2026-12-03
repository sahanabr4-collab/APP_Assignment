def sum_cubes(a, b):
    return sum(x**3 for x in range(a, b+1))

if __name__ == "__main__":
    a, b = map(int, input("Enter a b: ").split())
    print(sum_cubes(a, b))
