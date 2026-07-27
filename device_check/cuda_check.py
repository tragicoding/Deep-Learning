import torch

print("pytorch version:", torch.__version__)
print("cuda available:", torch.cuda.is_available())
print("cuda version:", torch.version.cuda)
print("GPU count:", torch.cuda.device_count())
print("current device:", torch.cuda.current_device())
print("current device name:", torch.cuda.get_device_name(torch.cuda.current_device()))
print("current device capability:", torch.cuda.get_device_capability(torch.cuda.current_device()))


print("current device memory alloacated:", torch.cuda.memory_allocated(torch.cuda.current_device()))
print("current device memory reserved:", torch.cuda.memory_reserved(torch.cuda.current_device()))
print("current device memory max allocated:", torch.cuda.max_memory_allocated(torch.cuda.current_device()))
print("current device memory max reserved:", torch.cuda.max_memory_reserved(torch.cuda.current_device()))
print("current device memory summary:", torch.cuda.memory_summary(torch.cuda.current_device(), abbreviated=False))


print("cudnn version:", torch.backends.cudnn.version())
print("cudnn available", torch.backends.cudnn.is_available())
