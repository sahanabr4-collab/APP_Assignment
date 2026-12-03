def palindromes(m, n):
    return [x for x in range(m, n + 1) if str(x) == str(x)[::-1]]

if __name__ == "__main__":
    m, n = map(int, input("Enter m and n: ").split())
    print(palindromes(m, n))
