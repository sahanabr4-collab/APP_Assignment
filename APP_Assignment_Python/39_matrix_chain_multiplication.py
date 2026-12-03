def matrix_chain(dimensions):
    n = len(dimensions)-1
    dp = [[0]*n for _ in range(n)]
    split = [[0]*n for _ in range(n)]
    for length in range(2, n+1):
        for i in range(n-length+1):
            j = i+length-1
            dp[i][j] = float("inf")
            for k in range(i,j):
                cost = dp[i][k] + dp[k+1][j] + dimensions[i]*dimensions[k+1]*dimensions[j+1]
                if cost < dp[i][j]: dp[i][j], split[i][j] = cost, k
    def order(i,j):
        if i == j: return f"A{i+1}"
        k = split[i][j]
        return f"({order(i,k)} x {order(k+1,j)})"
    return dp[0][n-1], order(0,n-1)

if __name__ == "__main__":
    dims = list(map(int, input("Dimensions (e.g. 10 30 5 60): ").split()))
    cost, sequence = matrix_chain(dims)
    print("Minimum multiplication cost:", cost)
    print("Optimal parenthesization:", sequence)
