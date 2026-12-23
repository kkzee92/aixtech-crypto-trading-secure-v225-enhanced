"""Base strategy class for asset-class specific implementations (v225)."""

from typing import Dict, Any

class BaseStrategy:
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError("Subclasses must implement generate_signal")
