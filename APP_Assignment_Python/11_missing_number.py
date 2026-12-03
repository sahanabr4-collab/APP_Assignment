def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)

if __name__ == "__main__":
    nums = list(map(int, input("Numbers: ").split()))
    print("Missing number:", missing_number(nums))
