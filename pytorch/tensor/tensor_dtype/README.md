- 다음과 같이 텐서의 자료형을 설정한다.

```python
tensor = torch.rand((2,3), dtype = torch.float)
```

<aside>

flaot : 64비트 실수형 (또는 torch.float32)

torch.float : 32비트 실수형 (또는 torch.float64)

</aside>

- 왠만하면 torch.* 형태로 명확히 한다.