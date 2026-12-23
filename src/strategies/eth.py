"""ETH strategy: momentum + relative strength with RSI, Bollinger, and regime filters (v225)."""

from src.strategies.base import BaseStrategy
from src.utils.indicators import regime, rsi_proxy, momentum_strength, bollinger_position_proxy, macd_proxy
from typing import Dict, Any

class ETHStrategy(BaseStrategy):
    def generate_signal(self, data: Dict[str, Any]) -> Dict[str, Any]:
        change = data.get("change_24h", 0)
        reg = regime(change)
        rsi = rsi_proxy(change)
        mom = momentum_strength(change)
        bb = bollinger_position_proxy(change)
        macd = macd_proxy(change)

        if change > 3.0 and rsi < 72 and bb < 1.0 and macd > 0.1 and reg != "high_volatility":
            action = "LONG_BIAS"
            conf = 0.64 + mom * 0.14
            reason = f"Positive momentum with relative strength (regime {reg}, RSI {rsi:.0f}, BB {bb:.2f})"
        elif change < -3.5 and rsi > 28 and macd < -0.1:
            action = "SHORT_BIAS"
            conf = 0.62 + mom * 0.11
            reason = f"Underperforming / negative relative strength in {reg} regime"
        else:
            action = "NEUTRAL"
            conf = 0.50 + abs(macd) * 0.05
            reason = f"ETH relative strength monitoring - neutral in {reg} regime (BB {bb:.2f})"
        return {"action": action, "confidence": conf, "reason": reason}
