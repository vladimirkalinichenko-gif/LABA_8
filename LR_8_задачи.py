# лягушка

# def frog_routes(n):
#     if n <= 0:
#         return 0
#
#     dp = [0] * (n + 1)
#     dp[1] = 1
#
#     for i in range(2, n + 1):
#         dp[i] = dp[i - 1]
#
#         if i >= 3:
#             dp[i] += dp[i - 2]
#
#         if i >= 4:
#             dp[i] += dp[i - 3]
#
#     return dp[n]
#
#
# m = frog_routes(7)
# print("Количество различных маршрутов:", m)





# матрица

# def min_path_sum(matrix):
#     if not matrix or not matrix[0]:
#         return 0
#
#     rows = len(matrix)
#     cols = len(matrix[0])
#
#     dp = [[0] * cols for _ in range(rows)]
#
#     dp[0][0] = matrix[0][0]
#
#     for j in range(1, cols):
#         dp[0][j] = dp[0][j - 1] + matrix[0][j]
#
#     for i in range(1, rows):
#         dp[i][0] = dp[i - 1][0] + matrix[i][0]
#
#     for i in range(1, rows):
#         for j in range(1, cols):
#             dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + matrix[i][j]
#
#     return dp[-1][-1]
#
#
# grid = [
#     [1, 3, 1],
#     [1, 5, 1],
#     [4, 2, 1]
# ]
#
# m = min_path_sum(grid)
# print("Минимальная сумма на пути:", m)




# монеты

# def min_coins(coins, amount):
#     dp = [float('inf')] * (amount + 1)
#
#     dp[0] = 0
#
#     for s in range(1, amount + 1):
#         for coin in coins:
#             if s >= coin:
#                 dp[s] = min(dp[s], dp[s - coin] + 1)
#
#     return dp[amount] if dp[amount] != float('inf') else -1
#
#
# coins = [1, 3, 4]
# s = 6
#
# m = min_coins(coins, s)
# print("Минимальное количество монет:", m)





# последовательность

# def length_of_list(nums):
#     if not nums:
#         return 0
#
#     dp = [1] * len(nums)
#
#     for i in range(1, len(nums)):
#         for j in range(i):
#             if nums[i] > nums[j]:
#                 dp[i] = max(dp[i], dp[j] + 1)
#
#     return max(dp)
#
#
# m = length_of_list([10, 9, 2, 5, 3, 7, 101, 18])
#
# print(
#     "Для заданной последовательности максимальная длина "
#     "возрастающей подпоследовательности:",
#     m
# )







# рюкзак

# def knapsack(weights, values, capacity):
#     n = len(weights)
#
#     dp = [[0] * (capacity + 1) for _ in range(n + 1)]
#
#     for i in range(1, n + 1):
#         for w in range(capacity + 1):
#
#             if weights[i - 1] <= w:
#                 dp[i][w] = max(
#                     dp[i - 1][w],
#                     dp[i - 1][w - weights[i - 1]] + values[i - 1]
#                 )
#             else:
#                 dp[i][w] = dp[i - 1][w]
#
#     return dp[n][capacity]
#
#
# weights = [2, 3, 4, 5]
# values = [3, 4, 5, 6]
# W = 5
#
# m = knapsack(weights, values, W)
#
# print("Максимальная ценность рюкзака:", m)
