다음과 같이 tensor를 생성한다.

```bash
torch.tensor()

또는

torch.Tensor()
```

<aside>

- 소문자
    - 입력된 데이터를 복사해 텐서로 변환하는 함수.
    - 데이터를 복사하기 때문에 무조건 이 전에 값이 존재해야 하며 입력된 데이터의 형식에 가장 적절한 텐서 자료형으로 변환된다.
- 대문자
    - tensor의 기본형으로 텐서 인스턴스를 생성하는 class 이다.
    - 인스턴스를 생성하기 때문에 값을 입력하지 않은 경우 비어 있는 tensor를 생성한다.
    - 자료형이 명확하게 표현된다.
    - 기본형으로 FloatTensor
    - LongTensor : 64비트 정수 텐서생성
</aside>

```python
import torch

print(torch.tensor([1,2,3])) 
print(torch.Tensor([[1,2,3],[4,5,6]]))
print(torch.LongTensor([1,2,3]))
print(torch.FloatTensor([1,2,3]))
```