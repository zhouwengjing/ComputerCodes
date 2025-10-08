import numpy as np

# KNN加权股票--分类
T = [
    [3, 104, -1],
    [2, 100, -1],
    [1, 81, -1],
    [101, 10, 1],
    [99, 5, 1],
    [98, 2, 1]
]

x = [18, 90]
K = 3
listDistance = []
for i in T:
    dis = np.sum((np.array(i[: -1]) - np.array(x)) ** 2) ** 0.5
    listDistance.append([dis, i[-1]])

listDistance.sort()

print(listDistance)
weight = [1/(i[0] + 0.001) for i in listDistance[: K]]
print(weight)
weight /= sum(weight)
print(weight)

pre = -1 if sum([1 / i[0] * i[1] for i in listDistance[: K]]) < 0 else 1
print(pre) d