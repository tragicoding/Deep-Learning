# PyTorch CUDA 환경 확인

`cuda_check.py`는 PyTorch, CUDA, GPU 메모리, cuDNN 정보를 출력하는 스크립트입니다.

## 실행 방법

```bash
cd device_check
python cuda_check.py
```

> 이 스크립트는 현재 CUDA 장치의 정보를 직접 조회하므로 CUDA를 사용할 수 있는
> GPU 환경에서 실행해야 합니다. CUDA를 사용할 수 없는 환경에서는
> `torch.cuda.current_device()` 호출부터 오류가 발생할 수 있습니다.

## 확인 항목

### PyTorch 및 CUDA

```python
torch.__version__          # 설치된 PyTorch 버전
torch.cuda.is_available()  # CUDA 사용 가능 여부
torch.version.cuda         # PyTorch 빌드에 사용된 CUDA 버전
```

### GPU 장치

```python
torch.cuda.device_count()                       # PyTorch가 인식한 GPU 개수
torch.cuda.current_device()                     # 현재 GPU 장치 인덱스
torch.cuda.get_device_name(
    torch.cuda.current_device()
)                                               # 현재 GPU 이름
torch.cuda.get_device_capability(
    torch.cuda.current_device()
)                                               # 현재 GPU의 Compute Capability
```

### GPU 메모리

```python
torch.cuda.memory_allocated(
    torch.cuda.current_device()
)  # 현재 텐서가 사용 중인 GPU 메모리

torch.cuda.memory_reserved(
    torch.cuda.current_device()
)  # PyTorch 캐시 할당자가 확보한 GPU 메모리

torch.cuda.max_memory_allocated(
    torch.cuda.current_device()
)  # 실행 후 현재까지 텐서에 사용된 GPU 메모리의 최댓값

torch.cuda.max_memory_reserved(
    torch.cuda.current_device()
)  # 실행 후 현재까지 PyTorch가 확보한 GPU 메모리의 최댓값

torch.cuda.memory_summary(
    torch.cuda.current_device(),
    abbreviated=False,
)  # 현재 GPU의 상세 메모리 통계
```

메모리 관련 수치는 바이트 단위로 출력됩니다. 스크립트는 별도의 텐서를 생성하지
않으므로 할당량이 `0`이거나 매우 작게 표시될 수 있습니다.

### cuDNN

```python
torch.backends.cudnn.version()       # cuDNN 버전
torch.backends.cudnn.is_available()  # cuDNN 사용 가능 여부
```
