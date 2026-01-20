import torch

x = torch.tensor(7)
x = torch.tensor([4,3,7,6,5])
x = torch.tensor([
    [3,4],
    [1,2]
])
x = torch.tensor([
    [4,3,7,6,4]
])

x = torch.tensor([
    [4],
    [3],
    [7],
    [6],
    [4]
])

A = torch.tensor([
    [1,5],
    [7,4]
])

print(A.T)