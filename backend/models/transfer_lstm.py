from typing import Any
import torch
from .lstm_model import SimpleLSTM


class TransferLSTM:
    """Lightweight wrapper for transfer-learning behavior."""
    def __init__(self, input_dim: int, pretrained_path: str = None):
        self.model = SimpleLSTM(input_dim)
        if pretrained_path:
            self.load(pretrained_path)

    def load(self, path: str):
        self.model.load_state_dict(torch.load(path, map_location="cpu"))

    def save(self, path: str):
        torch.save(self.model.state_dict(), path)
