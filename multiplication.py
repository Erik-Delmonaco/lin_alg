import torch

A = torch.tensor([
    [5],
    [1],
    [-1]
])

B = torch.tensor([
    [1,-2,-4]
])

print(A@B)