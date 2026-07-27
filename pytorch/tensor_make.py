import torch

#tensor는 자동으로 자료형을 할당한다
#tensor는 입력 데이터를 복사해서 tensor로 만들어진다.
print(torch.tensor([1,2,3])) 

#Tensor는 입력 데이터를 복사하지 않고 tensor로 만들어진다.
#Tensor는 텐서 인스턴스를 생성한다.
#Tensor는 값을 입력하지 않으면 비어잇는 tensor를 생성한다.
#Tensor는 Float이 기본 자료형이다. 
print(torch.Tensor([[1,2,3],[4,5,6]]))

#LongTensor : 64비트 정수형 텐서생성 
print(torch.LongTensor([1,2,3]))
print(torch.FloatTensor([1,2,3]))


