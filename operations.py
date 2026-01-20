import torch

A = torch.tensor([
    [4,1,1],
    [8,-9,-8],
    [-3,7,6]
])

B = torch.tensor([
    [-2,2,-9],
    [7,2,9],
    [-2,-6,9]
])

C = torch.tensor([
    [3,-8,-3],
    [8,-2,6],
    [-6,4,-7]
])

print((-2*A)*B+C)
