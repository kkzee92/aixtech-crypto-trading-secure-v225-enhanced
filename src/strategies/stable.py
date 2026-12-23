"""Stablecoin strategy: enhanced depeg detection and stability monitoring (v225)."""

from src.strategies.base import BaseStrategy
from typing import Dict, Any

class StableStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        price = data.get("price", 1.0)
        change = data.get("change_24h", 0)

        depeg = abs(price - 1.0)
        if depeg > 0.012 or abs(change) > 1.2:
            action = "CAUTION"
            conf = 0.78
            reason = f"Potential depeg or instability detected (price {price:.4f}, 24h change {change:.2f}%)"
        elif depeg > 0.004:
            action = "MONITOR"
            conf = 0.62
            reason = f"Minor deviation from peg observed (price {price:.4f})"
        else:
            action = "STABLE"
            conf = 0.88
            reason = "Peg stable within normal bounds"
        return {"action": action, "confidence": conf, "reason": reason}
