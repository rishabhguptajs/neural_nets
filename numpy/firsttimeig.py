import numpy as np

x = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120]
])

# print(x.shape)
# print(x.ndim)

# print(x[1][2])
# print(x[0][0])
# print(x[2][3])
# print(x[2][1])

# print(x[-1])
# print(x[-1][-1])
# print(x[-1][-4])
# print(x[-2][-2])

# print(x[0, 1:4])
# print(x[0, (0, 2)])
# print(x[0:3, (1, 2)])

# print("SOME RANDOM")
# print(x[0:3, (-1, -2, -3, -4)])

mask = x > 75

# print(mask)
# print(x[mask])

mask1 = x % 20 == 0

# print(x[mask1])

rows = [0, 2]
cols = [1, 3]

# print(x[rows, cols])

scores = np.array([
    [0.1, 0.8, 0.2, 0.9],
    [0.7, 0.3, 0.6, 0.4],
    [0.2, 0.95, 0.5, 0.1]
])

mask2 = scores > 0.75

# print(scores[0:4,1])

print(scores[[0, 2]][:, [1, 3]])