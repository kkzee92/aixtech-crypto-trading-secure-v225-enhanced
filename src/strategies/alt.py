"""Altcoin strategy: mean-reversion with volatility regime filters, Bollinger, and confluence (v225)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import regime, rsi_proxy, bollinger_position_proxy, volume_price_confluence
from typing import Dict, Any

class AltStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        volume = data.get("volume_24h", 0)
        mcap = data.get("market_cap", 0)
        reg = regime(change)
        rsi = rsi_proxy(change)
        bb = bollinger_position_proxy(change)
        conf = volume_price_confluence(change, volume, mcap)

        if abs(change) > 8.0 and reg == "high_volatility":
            if change > 8.0 and rsi > 68 and bb > 0.8:
                action = "SHORT_BIAS"
                conf = 0.66
                reason = f"Extreme upside in high-vol regime — mean-reversion candidate (RSI {rsi:.0f}, BB {bb:.2f})"
            elif change < -8.0 and rsi < 32 and bb < -0.8:
                action = "LONG_BIAS"
                conf = 0.68
                reason = f"Extreme downside in high-vol regime — potential mean-reversion (RSI {rsi:.0f})"
            else:
                action = "NEUTRAL"
                conf = 0.48
                reason = f"High volatility observed; awaiting clearer mean-reversion setup"
        elif change > 5.0 and conf > 0:
            action = "LONG_BIAS"
            conf = 0.59
            reason = "Positive momentum in altcoin with volume support"
        elif change < -5.0:
            action = "SHORT_BIAS"
            conf = 0.56
            reason = "Negative momentum in altcoin"
        else:
            action = "NEUTRAL"
            conf = 0.49
            reason = f"Neutral / ranging in {reg} regime for altcoin (BB {bb:.2f})"
        return {"action": action, "confidence": conf, "reason": reason}
