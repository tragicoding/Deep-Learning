```python
import torch

tensor = torch.rand(1,2)

print(tensor)
print(tensor.shape)
print(tensor.dtype)
print(tensor.device)

tensor([[0.7009, 0.4642]])
torch.Size([1, 2])
torch.float32
cpu
```

- shape : 형태
- dtype : 자료형
- device : 장치