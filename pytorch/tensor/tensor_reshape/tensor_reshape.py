import torch

tensor = torch.rand(3,4)
print(tensor.shape)
print(tensor)

print()

tensor = tensor.reshape(4,3)
print(tensor.shape)
print(tensor)