import torch
print("torch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("CUDA version (from build):", torch.version.cuda)
    print("cuDNN version:", torch.backends.cudnn.version())
    print("GPU count:", torch.cuda.device_count())
    print("Current device:", torch.cuda.get_device_name(0))
