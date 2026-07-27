- reshape() 함수는 텐서의 차원을 원하는 형태로 변환할 수 있다.

```python
import torch

tensor = torch.rand(3,4)
print(tensor.shape)
print(tensor)

print()

tensor = tensor.reshape(4,3)
print(tensor.shape)
print(tensor)

torch.Size([3, 4])
tensor([[0.0967, 0.7914, 0.7279, 0.6045],
        [0.8083, 0.3931, 0.7380, 0.1773],
        [0.6458, 0.4523, 0.0494, 0.7979]])

torch.Size([4, 3])
tensor([[0.0967, 0.7914, 0.7279],
        [0.6045, 0.8083, 0.3931],
        [0.7380, 0.1773, 0.6458],
        [0.4523, 0.0494, 0.7979]])
```