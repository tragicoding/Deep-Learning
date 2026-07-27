import torch

tensor = torch.rand((2,3) , dtype = torch.float) #32bits
print(tensor)
print(tensor.shape)

tensor = torch.rand((2,3),dtype = float) #64bits
print(tensor)
print(tensor.shape)