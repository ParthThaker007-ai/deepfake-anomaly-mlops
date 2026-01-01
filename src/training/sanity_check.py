import torch
import numpy as np

print("Torch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("Random:", np.random.rand(3))
