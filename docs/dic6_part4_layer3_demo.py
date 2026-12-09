"""
DIC6 Part 4 — Layer 3 Constrained Decoding & Deterministic Tool Interface Prototype
Hybrid TPA-Agent (Compound AI System | UC Berkeley CS294-196 Alignment)
"""

from typing import List, Literal, Optional
import json
from pydantic import BaseModel, Field


# ==========================================
# 1. 定義嚴格的 JSON Schema（約束 LLM 輸出空間）
# ==========================================
class PriceActionReasoning(BaseModel):
    is_valid_setup: bool = Field(
        ...,
        description="綜合供需區位置與量價特徵，是否構成有效價格行為進場設定",
    )
    pattern_detected: Literal[
        "Liquidity_Sweep",
        "Pinbar_Absorption",
        "SR_Flip",
        "No_Clear_Pattern",
    ] = Field(..., description="辨識到的標準裸 K 價格行為型態")
    structural_bias: Literal["BULLISH", "BEARISH", "NEUTRAL"] = Field(
        ..., description="當前市場結構方向"
    )
    evidence: List[str] = Field(
        ...,
        min_length=1,
        max_length=3,
        description="支持判斷的客觀證據鏈（限 1-3 點）",
    )
    rejection_reason: Optional[str] = Field(
        None, description="若 is_valid_setup 為 False，說明拒絕原因"
    )


# ==========================================
# 2. Layer 2 確定性工具（空間結構 + XGBoost 模擬介面）
# ==========================================
def deterministic_tool_pipeline(ohlcv_snapshot: dict) -> dict:
    """
    所有浮點數運算與機率估計皆在此完成，嚴禁交由 LLM 估算。
    """
    return {
        "symbol": ohlcv_snapshot["symbol"],
        "timeframe": ohlcv_snapshot["timeframe"],
        "pit_timestamp": ohlcv_snapshot.get("pit_timestamp", "2026-12-09T10:15:00Z"),
        "current_price": 63950.0,
        "demand_zone": [63800.0, 64000.0],
        "supply_zone": [65200.0, 65500.0],
        "atr_14": 100.0,
        "volume_zscore": 2.3,
        "candle_shape": "long_lower_wick_reclaim",
        "xgb_win_prob": 0.62,  # Layer 2.2 校準後 XGBoost 輸出
    }


# ==========================================
# 3. Layer 3 受約束 LLM 推理（Constrained Decoding）
# ==========================================
def run_constrained_llm_agent(tool_output: dict) -> PriceActionReasoning:
    """
    實務串接 OpenAI / Gemini API 時：
    - 設定 temperature=0.0 降低跨次執行變異
    - 傳入 response_format=PriceActionReasoning 強制輸出符合 Schema 的 JSON
    """
    # --- 實際 API 呼叫示意（以 OpenAI SDK 為例）---
    # response = client.beta.chat.completions.parse(
    #     model="gpt-4o-mini",  # 或輕量 MoE 模型以守住 < 1200ms 延遲
    #     temperature=0.0,
    #     messages=[
    #         {
    #             "role": "system",
    #             "content": "你是價格行為分析師，僅根據輸入的結構化數據判讀型態，禁止自行計算停損或倉位。",
    #         },
    #         {"role": "user", "content": json.dumps(tool_output, ensure_ascii=False)},
    #     ],
    #     response_format=PriceActionReasoning,
    # )
    # return response.choices[0].message.parsed

    # 本地確定性測試範例
    return PriceActionReasoning(
        is_valid_setup=True,
        pattern_detected="Liquidity_Sweep",
        structural_bias="BULLISH",
        evidence=[
            "價格回測未測試需求區上緣 ($63,800-$64,000) 並強勢收回",
            "Volume Z-score 達 +2.3 且收長下影線，顯示被動吸收",
        ],
        rejection_reason=None,
    )


# ==========================================
# 4. Layer 4 程式化風控引擎（含手續費淨期望值與強制 WAIT/NO_TRADE）
# ==========================================
def programmatic_risk_engine(
    tool_data: dict,
    reasoning: PriceActionReasoning,
    w_th: float = 0.55,
    rr_th: float = 2.0,
    k_atr: float = 0.5,
    risk_tolerance: float = 0.01,
    taker_fee: float = 0.0004,
    slippage: float = 0.0002,
) -> dict:
    w = tool_data["xgb_win_prob"]
    if w < w_th:
        return {"status": "WAIT/NO_TRADE", "reason": f"Win prob {w:.2f} < {w_th}"}

    entry = tool_data["current_price"]
    sl = tool_data["demand_zone"][0] - (k_atr * tool_data["atr_14"])
    tp = tool_data["supply_zone"][0]
    stop_dist = entry - sl
    rr = (tp - entry) / stop_dist
    friction_r = ((2.0 * taker_fee + slippage) * entry) / stop_dist
    expectancy_nom = (w * rr) - (1.0 - w)
    expectancy_net = expectancy_nom - friction_r

    if rr >= rr_th and expectancy_net > 0 and reasoning.is_valid_setup:
        return {
            "status": "APPROVED",
            "pit_timestamp": tool_data["pit_timestamp"],
            "entry": entry,
            "stop_loss": sl,
            "take_profit": tp,
            "rr": round(rr, 2),
            "expectancy_nom_R": round(expectancy_nom, 2),
            "friction_cost_R": round(friction_r, 3),
            "expectancy_net_R": round(expectancy_net, 2),
            "max_account_risk": f"{risk_tolerance * 100:.1f}%",
            "pattern": reasoning.pattern_detected,
            "evidence": reasoning.evidence,
        }

    return {
        "status": "WAIT/NO_TRADE",
        "reason": f"RR ({rr:.2f}) < {rr_th}, Net Expectancy ({expectancy_net:.2f}) <= 0, or Structural Rejection",
    }


# ==========================================
# 5. 端到端執行測試
# ==========================================
if __name__ == "__main__":
    mock_market = {
        "symbol": "BTC/USDT",
        "timeframe": "15m",
        "pit_timestamp": "2026-12-09T10:15:00Z",
    }
    features = deterministic_tool_pipeline(mock_market)
    llm_decision = run_constrained_llm_agent(features)
    final_report = programmatic_risk_engine(features, llm_decision)
    print(json.dumps(final_report, indent=2, ensure_ascii=False))
