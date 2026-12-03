def single_number(nums):
    result = 0
    for value in nums:
        result ^= value
    return result

if __name__ == "__main__":
    nums = list(map(int, input("Enter integers separated by spaces: ").split()))
    print("Single number:", single_number(nums))
