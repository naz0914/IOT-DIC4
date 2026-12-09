# DIC6 Part 3: Predictive Uncertainty, Calibration, and Decision Reliability in Hybrid TPA-Agent

> **Bilingual Overview（中文導讀）**：本文件為 **DIC6 第三部分完整學術報告**，基於原初稿 `HybridTPAAgentUncertaintyandReliabilitySection.pdf` 進行系統性擴充與規格校準。除修正原稿表格超出版面與引用作者缺漏（補齊 Koviazin et al., ACM ICAIF '26 正式引文）外，進一步補全 **Platt / Isotonic 機率校準與 ECE 誤差度量**、**含 0.04% Taker 手續費與滑點之淨期望值 $E^{\text{net}}_t$ 推導**、**多空雙向風控幾何公式與部位規模**、**重複執行一致率（CR）數學定義**、**Algorithm 1 不確定性感知與三級降級演算法**、**`WAIT/NO_TRADE` 反事實機會成本指標**，以及對齊 `RQ1`–`RQ5` 與 `P1`/`P2` 技術路徑之完整驗證矩陣。  
> **Project Team**：7115056027 Chen Po-An, 7114056115 Hou Chia-Min, 7114068023 Chen Wei-Shuo, 7114068027 Chen Mu-Te, 7115068026 Ku Fu-Mien  
> **Repository**：`https://github.com/naz0914/IOT-DIC4.git` ｜ **Aligned Standards**：2020 A-Z SOP & OpenSpec SDD

---

## Abstract

In high-frequency and intraday cryptocurrency markets (`BTC/USDT`, `ETH/USDT` at `5m` and `15m` intervals), decision reliability cannot be established through directional accuracy or isolated backtest returns alone. This section formalizes the probabilistic uncertainty decomposition, probability calibration protocol, generative variance controls, and abstention mechanics of **Hybrid TPA-Agent**—a decoupled four-layer trading decision-support architecture positioned at the intersection of **Deep Learning Success Paths `P1` (Hybrid Architecture / Sparse MoE)** and **`P2` (Sequential Modeling / Selective SSM)**. Specifically, we decompose total decision instability into five operational sources: *aleatoric microstructure noise*, *epistemic out-of-distribution (OOD) regime shifts*, *probability miscalibration*, *LLM generative stochasticity*, and *historical information leakage / infrastructure failure*. We derive a strictly point-in-time (PIT), friction-adjusted net expectancy formulation, define quantitative audit metrics including Brier Score, Expected Calibration Error (ECE), Run-to-Run Decision Consistency Rate (CR), and Counterfactual Net Abstention Value (NAV), and specify a deterministic conjunctive gating algorithm with three-level fail-safe degradation. All proposed target thresholds remain explicitly falsifiable hypotheses pending four-stage empirical validation.

---

## 1. Predictive Uncertainty and Decision Reliability in Short-Term Trading

In high-frequency and intraday financial markets, reliable decision support requires not only accurate directional estimation but also explicit quantification and architectural containment of predictive uncertainty. Following the standard decomposition in probabilistic machine learning [1], total predictive uncertainty is partitioned into **aleatoric uncertainty** and **epistemic uncertainty**:

- **Aleatoric uncertainty** stems from inherent, irreducible stochasticity in market observations—including microstructure noise, bid–ask bounce, and random order-flow fluctuations in 5-minute and 15-minute OHLCV time series [8]. Even an oracle with infinite historical data cannot drive aleatoric variance to zero.
- **Epistemic uncertainty** reflects limitations in model knowledge, parameter estimation, or regime coverage. It intensifies sharply during structural breaks, liquidity vacuums, and out-of-distribution (OOD) macroeconomic shocks—such as the October 2025 cryptocurrency sell-off exceeding **\$19 billion** in leveraged liquidations with a >14% two-day drop in BTC [7].

Lakshminarayanan et al. [1] established Deep Ensembles as a principled, non-Bayesian approach to predictive uncertainty estimation and probability calibration, while Guo et al. [9] demonstrated that high-capacity models can achieve strong classification accuracy yet remain severely overconfident unless audited with reliability diagrams and Expected Calibration Error (ECE). Similarly, gradient-boosted decision trees such as **XGBoost** [2] deliver rapid nonlinear tabular inference ($\mathcal{O}(T \times D)$, `< 5 ms`), yet raw tree scores require strict post-hoc calibration via proper scoring rules before entering expected-value risk equations.

When Large Language Model (LLM) agents are integrated into trading workflows [10], two additional failure modes emerge beyond classical machine learning uncertainty:

1. **Generative Stochasticity**: Koviazin et al. [5] (ACM ICAIF '26) empirically evaluated the reproducibility of the *TradingAgents* framework on Google equity data and showed that at standard sampling temperature ($T = 1$), identical market inputs yield cumulative return standard deviations of **9.0 to 9.4 percentage points** across repeated runs (GPT-4o and Qwen3:30B), failing to significantly outperform passive buy-and-hold benchmarks.
2. **Historical Information Leakage**: *FinForesight* [6] evaluated 22 financial models across 1,119 tasks (27 temporal comparisons) and found that 25 of 27 historical comparisons suffered from pretraining recall or unconstrained retrieval leakage; enforcing strict **Point-in-Time (PIT)** controls and leakage filtering reduced the historical-to-live evaluation gap from `0.1203` to `0.0285` (a **76%** reduction).

Furthermore, market microstructure context strongly modulates uncertainty. Two candlestick formations with identical scalar indicator readings (e.g., oversold RSI or elevated Volume Z-score) frequently exhibit opposite outcome distributions depending on their spatial alignment with unmitigated institutional Supply and Demand (S&D) zones [3] and prevailing liquidity depth [8]. Low-liquidity volume traps—where small retail market orders trigger anomalous Volume Z-score spikes during thin-book consolidation—can mislead pure tabular classifiers unless audited by structured price-action context.

Within the broader 1986–2027 **Top 10 AI Success Paths (`S1–S10`)** mapped in DIC6 Part 1, **Hybrid TPA-Agent** explicitly traces its foundational reliability genealogy along **`S8` (Trustworthy & Uncertainty-Aware AI: 1950 Brier Score → 1999 Platt Scaling → 2017 Deep Ensembles [1] & ECE [9] → 2026 PIT Anti-Leakage & Selective Abstention [6])**, anchored at the intersection of **`S1`/`P1` (Hybrid Architecture / Sparse MoE + Constrained Decoding)** [11], [12], **`S2`/`P2` (Sequential Modeling / Selective SSM Mamba-2)** [13], **`S6` (Agentic Reasoning)**, and **`S10` (Calibrated Tabular Boosting)** [2]. Every selected component resides on a mainstream success trajectory rather than niche or unvalidated architectures, isolating each uncertainty source via strict functional decoupling.

---

## 2. Probabilistic Formulation, Calibration Auditing, and Friction-Adjusted Expectancy

### 2.1 Point-in-Time Conditioned Predictive Distribution

Instead of producing an uncalibrated point price forecast or opaque binary action,

$$\hat{y}_t = f_\theta(x_t), \tag{1}$$

an uncertainty-aware trading architecture estimates a calibrated conditional outcome distribution given local microstructure features $x_t$, deterministic spatial structure $Z_t$ (unmitigated S&D zones, Volume Profile High Volume Nodes, and S/R Flip states [3]), and strictly Point-in-Time (PIT) historical data $\mathcal{D}_{\le t} = \{b_\tau : \text{close\_time}(b_\tau) \le t\}$:

$$p(y_t \mid x_t, Z_t, \mathcal{D}_{\le t}), \tag{2}$$

where $y_t \in \{0, 1\}$ indicates whether a candidate setup reaches its deterministic take-profit target prior to stop-loss invalidation within the predefined evaluation horizon.

To eliminate overconfidence in raw XGBoost logits $\hat{s}_t$, a monotonic post-hoc calibration mapping $g_\phi(\cdot)$ (Platt Scaling or Isotonic Regression) is fitted strictly on a chronological validation split $\mathcal{D}_{\text{val}}$ (zero random shuffling):

$$W_t = P(y_t = 1 \mid x_t, Z_t, \mathcal{D}_{\le t}) = g_\phi(\hat{s}_t). \tag{3}$$

### 2.2 Proper Scoring Rules and Calibration Auditing

Calibration quality is jointly audited using the **Brier Score (BS)** [1] and **Expected Calibration Error (ECE)** [9] across $M$ equal-width confidence bins $\{B_1, \dots, B_M\}$:

$$\text{BS} = \frac{1}{N} \sum_{i=1}^{N} (W_i - y_i)^2, \tag{4}$$

$$\text{ECE} = \sum_{m=1}^{M} \frac{|B_m|}{N} \left| \text{acc}(B_m) - \text{conf}(B_m) \right|, \tag{5}$$

where $\text{acc}(B_m) = \frac{1}{|B_m|}\sum_{i \in B_m} y_i$ and $\text{conf}(B_m) = \frac{1}{|B_m|}\sum_{i \in B_m} W_i$. Auditing both BS and ECE ensures that an estimated win probability (e.g., $W_t = 0.60$) reflects empirical hit rates rather than inflated tree confidence, preventing downstream expectancy distortion.

### 2.3 Deterministic Volatility-Buffered Geometry and Friction-Adjusted Expectancy

To prevent numerical hallucination and isolate LLM variance, all price boundaries, Risk-Reward ratios, expectancy values, and position sizes are executed exclusively in deterministic Python modules (Layer 2.1 and Layer 4.1).

- **Long Setup**: Entry at $P_{\text{entry}}$, volatility-buffered stop-loss outside the demand boundary $P_{\text{sl}} = P_{\text{demand\_low}} - k_{\text{ATR}} \cdot \text{ATR}_t$, and take-profit ahead of the nearest opposing supply zone $P_{\text{tp}} = P_{\text{supply\_low}}$.
- **Short Setup**: Entry at $P_{\text{entry}}$, stop-loss $P_{\text{sl}} = P_{\text{supply\_high}} + k_{\text{ATR}} \cdot \text{ATR}_t$, and take-profit $P_{\text{tp}} = P_{\text{demand\_high}}$.

Let $R_t = |P_{\text{entry}} - P_{\text{sl}}| > 0$ denote the unit stop-loss price distance. The geometric Risk-Reward ratio is computed deterministically as:

$$RR_t = \frac{|P_{\text{tp}} - P_{\text{entry}}|}{|P_{\text{entry}} - P_{\text{sl}}|}. \tag{6}$$

Normalizing per-trade stop-loss risk to $1.0 R$, the nominal mathematical expectancy is $E^{\text{nom}}_t = W_t \cdot RR_t - (1 - W_t)$. However, as highlighted by cryptocurrency microstructure research [8], transaction friction—specifically exchange Taker fees ($c_{\text{fee}} = 0.04\%$ per side, i.e., $2 c_{\text{fee}}$ round-trip) and execution slippage $\delta_{\text{slip}}$—rapidly erodes nominal edge on short timeframes. Expressing total friction in $R$-multiples yields the **friction-adjusted net expectancy**:

$$c_{R,t} = \frac{(2 c_{\text{fee}} + \delta_{\text{slip}}) \cdot P_{\text{entry}}}{|P_{\text{entry}} - P_{\text{sl}}|}, \qquad E^{\text{net}}_t = W_t \cdot RR_t - (1 - W_t) - c_{R,t}. \tag{7}$$

Per-trade position size is deterministically capped by user risk tolerance $R_{\text{tol}}$ (default $1\%$, hard upper bound $5\%$):

$$\text{Pos}_t = \frac{\text{Equity}_t \cdot R_{\text{tol}}}{|P_{\text{entry}} - P_{\text{sl}}|}, \qquad R_{\text{tol}} \in (0, 0.05]. \tag{8}$$

Importantly, initial gating thresholds ($W_{\text{th}} = 0.55$, $RR_{\text{th}} = 2.0$, and $k_{\text{ATR}}$) are explicitly designated as **testable hyperparameters** subject to sensitivity sweeps rather than presumed universal optima.

---

## 3. Controlling Generative Stochasticity and Enforcing Reproducibility

To directly address the `9.0–9.4` percentage-point run-to-run variability documented in *TradingAgents* [5], Hybrid TPA-Agent enforces three structural constraints on Layer 3 (`Planner & Reasoning Agent`):

1. **Strict Numerical-Semantic Isolation**: The LLM receives only a read-only JSON payload containing deterministic zone coordinates, microstructure ratios, calibrated $W_t$, and formal Price Action rules (`Pinbar Absorption`, `Liquidity Sweep`, `ChoCh`, `S/R Flip`). The agent is strictly prohibited from computing, altering, or overriding `entry`, `sl`, `tp`, `RR`, or `Pos`, targeting a **Numerical Violation Rate (NVR) of 0%**.
2. **Low-Latency Sparse MoE + Constrained Decoding (`P1` Frontier)**: Pairing lightweight Sparse Mixture-of-Experts inference [12] with deterministic sampling ($T = 0.0$, pinned model version) and Finite-State Machine (FSM) JSON Schema **Constrained Decoding** [11] guarantees 100% syntactic schema compliance with negligible logit-masking overhead, preserving the `800–1200 ms` LLM budget (total end-to-end latency `< 1.5 s`).
3. **Quantitative Reproducibility Auditing**: Across a test set $\mathcal{S}$ of identical PIT market snapshots evaluated over $K$ independent repeated runs (e.g., $K = 5$), the **Run-to-Run Decision Consistency Rate (CR)** is defined as:

$$\text{CR} = \frac{1}{|\mathcal{S}|} \sum_{s \in \mathcal{S}} \frac{\max_{a \in \{\text{APPROVED}, \text{WAIT}\}} \sum_{k=1}^{K} \mathbb{I}\!\left(d^{(k)}_s = a\right)}{K}, \tag{9}$$

where $\mathbb{I}(\cdot)$ is the indicator function and $d^{(k)}_s$ is the system output on run $k$. Unlike single-seed backtests, our protocol reports the full performance distribution, worst-case drawdown, and CR (hypothesized target: **CR > 95%** vs. expected `< 60%` for unconstrained pure-LLM baselines). Following FinForesight [6], we also audit reasoning faithfulness separately from directional forecasting accuracy so fluent explanations are never conflated with predictive edge.

---

## 4. Disciplined Abstention (`WAIT / NO_TRADE`), Counterfactual Auditing, and Fail-Safe Degradation

### 4.1 Deterministic Conjunctive Gating Rule

Regulatory findings from SEBI [4]—showing that **87.7%** of 7.86 million individual equity derivatives traders incurred net losses in FY26, with only **0.5%** profitable every year over five consecutive years and **90–92%** of two-year losers continuing to lose in the third year—underscore that disciplined abstention is as critical as signal generation. While SEBI's equity-derivatives rates cannot be directly equated to cryptocurrency perpetual futures, the behavioral failure mechanism (overtrading under noise) motivates elevating `WAIT / NO_TRADE` to a first-class decision state.

Hybrid TPA-Agent outputs an `APPROVED` candidate if and only if all deterministic, probabilistic, semantic, and operational health gates pass simultaneously:

$$d_t = \begin{cases} \text{APPROVED}, & \text{if } (W_t \ge W_{\text{th}}) \land (RR_t \ge RR_{\text{th}}) \land (E^{\text{net}}_t > 0) \land (v^{\text{LLM}}_t = 1) \land (\text{Health}_t = \text{OK}) \\ \text{WAIT / NO\_TRADE}, & \text{otherwise.} \end{cases} \tag{10}$$

Here $v^{\text{LLM}}_t \in \{0, 1\}$ denotes the schema-validated structural confirmation from Layer 3, and $\text{Health}_t$ verifies real-time feed liveness and timeout bounds.

### 4.2 Algorithm 1: Uncertainty-Aware Gating and Three-Level Fail-Safe Pipeline

```text
Algorithm 1: Hybrid TPA-Agent Uncertainty-Aware Decision & Fail-Safe Pipeline
Input : PIT OHLCV snapshot D_{<=t} (N = 200..500), user risk config (R_tol <= 5%, c_fee, delta_slip)
Output: DecisionReport {status in {APPROVED, WAIT/NO_TRADE}, geometry, audit_evidence, config_hash}

01: [Layer 1.2 | < 50 ms] Verify feed heartbeat <= 2s and strictly filter bar.close_time <= t;
02: if feed_outage > 30s or OOD_volatility_breaker triggered then
03:     Trigger Level-3 Emergency Alert & defensive hedge/close; return WAIT/NO_TRADE ("L3_FAILSAFE")
04: if heartbeat > 2s or exchange-side hard SL unverified for open positions then
05:     Lock new entries (Level-1/Level-2 protection); return WAIT/NO_TRADE ("L1_L2_DEGRADED")
06: [Layer 2.1 | < 15 ms] Z_t <- DeterministicSDZoneEngine(D_{<=t})   // O(N) Swing + O(N log B) HVN + S/R Flip
07: if price not aligned with valid UNMITIGATED or SR_FLIP zone then
08:     return WAIT/NO_TRADE ("NO_SPATIAL_STRUCTURE")
09: [Layer 2.2 | < 5 ms]  W_t <- CalibratedXGBoost(x_t, Z_t)          // Optional P2 slot: Mamba-2 SSM encoder
10: if W_t < W_th then                                                // Fast short-circuit (< 20 ms total)
11:     Log counterfactual snapshot; return WAIT/NO_TRADE ("LOW_CALIBRATED_WINRATE")
12: [Layer 3.2 | 0.8-1.2s] {v_LLM, evidence, risk_flags} <- ConstrainedMoE_CoT(JSON(x_t, Z_t, W_t), KB, T=0)
13: if LLM timeout or JSON schema violation or v_LLM == 0 then
14:     Log counterfactual snapshot; return WAIT/NO_TRADE ("SEMANTIC_REJECT_OR_TIMEOUT")
15: [Layer 4.1 | < 5 ms]  Compute deterministic P_sl, P_tp, RR_t, c_{R,t}, E_net_t, and Pos_t (Eqs. 6-8)
16: if RR_t < RR_th or E_net_t <= 0 then
17:     Log counterfactual snapshot; return WAIT/NO_TRADE ("INSUFFICIENT_NET_EXPECTANCY")
18: [Layer 4.2 | < 5 ms]  Emit SHA-256 hash-locked DecisionCard to HITL UI (Lightweight Charts / Streamlit)
19: return APPROVED (awaiting explicit human confirmation)
```

### 4.3 Counterfactual Auditing of Non-Trading Quality (`RQ4`)

Evaluating only executed trades invites threshold gaming: setting $W_{\text{th}}$ arbitrarily high (e.g., `0.75`) may inflate nominal win rate while starving capital utilization. Therefore, every abstained candidate $j \in \mathcal{A}$ (signals rejected by Layer 2, Layer 3, or Layer 4) is logged with its counterfactual deterministic geometry and tracked over the subsequent market trajectory. Let $r^{\text{cf}}_j$ denote the realized friction-adjusted $R$-multiple had trade $j$ been taken. We define **Loss Avoidance Rate (LAR)** and **Net Abstention Value (NAV)** as:

$$\text{LAR} = \frac{1}{|\mathcal{A}|} \sum_{j \in \mathcal{A}} \mathbb{I}\!\left(r^{\text{cf}}_j < 0\right), \qquad \text{NAV} = \sum_{j \in \mathcal{A}, \, r^{\text{cf}}_j < 0} |r^{\text{cf}}_j| - \sum_{j \in \mathcal{A}, \, r^{\text{cf}}_j > 0} r^{\text{cf}}_j. \tag{11}$$

A strictly positive $\text{NAV} > 0$ demonstrates that avoided losses exceed missed profitable opportunities, rigorously answering `RQ4`.

---

## 5. Uncertainty Taxonomy and Falsifiable Verification Protocol

### Table 1: Taxonomy of Uncertainty Sources, Manifestations, Architectural Mitigations, and Quantitative Audit Metrics in Hybrid TPA-Agent

| Uncertainty Source | Manifestation in Short-Term Trading | Hybrid TPA-Agent Mitigation | Quantitative Audit Metric & Target |
| :--- | :--- | :--- | :--- |
| **Aleatoric Uncertainty** | 5m/15m microstructure noise, bid–ask bounce, low-liquidity whipsaws | Discard `1m` noise; deterministic S&D zones + ATR stop-loss buffer; future `P2` Mamba-2 $\mathcal{O}(N)$ denoising slot | False-breakout filter rate, friction-adjusted Profit Factor & Sharpe |
| **Epistemic / OOD Uncertainty** | Structural regime breaks, concept drift, liquidity crashes (Oct 2025 \$19B cascade) | Chronological splits, Oct 2025 liquidation stress testing, Level-3 OOD volatility breaker, `WAIT/NO_TRADE` gating | Stress-test MDD (target `≤ 12%`), module failure sequence, LAR & NAV |
| **Probability Miscalibration** | Overconfident raw ML win-rate scores distorting mathematical expectancy | Chronological Platt/Isotonic calibration + explicit friction-adjusted net expectancy $E^{\text{net}}_t$ (0.04% Taker + slippage) | Brier Score (BS), Expected Calibration Error (ECE), reliability diagrams |
| **Generative Stochasticity** | LLM run-to-run return variance (`9.0–9.4 pp` SD at $T=1$), numerical hallucination | Strict numerical-semantic decoupling + Sparse MoE + $T = 0.0$ + FSM JSON Constrained Decoding (`P1` frontier) | Run-to-Run Consistency Rate (target `CR > 95%`), Numerical Violation Rate (`0%`) |
| **Information Leakage & Infra Risk** | Historical pretraining recall (`25/27` FinForesight comparisons), API dropouts | Strict PIT snapshot guard (`close_time <= t`), SHA-256 hash-locked forward simulation, 3-level fail-safe + HITL UI | PIT future-data leakage (`0` records), end-to-end latency (`< 1.5 s`), API failure rate |

### Table 2: Four-Stage Reliability Verification and Ablation Matrix (`RQ1`–`RQ5`)

| Verification Stage / Model Variant | Primary Focus & Experimental Role | Linked Research Questions | Key Diagnostic Outputs |
| :--- | :--- | :---: | :--- |
| **Stage 1: Chronological Split Backtest** | Train / Val / Test ordered strictly in time on `BTC/USDT`, `ETH/USDT` (`5m`/`15m`); zero random K-fold | `RQ1`, `RQ2` | ROC-AUC, BS, ECE, Net PF, Sharpe, MDD |
| **Stage 2: Strict Point-in-Time (PIT) Audit** | Enforces `bar.close_time <= t` across OHLCV, zone state, and knowledge retrieval (FinForesight protocol) | `RQ5` | Historical vs. PIT score gap, leakage count (`0`) |
| **Stage 3: Extreme Liquidation Stress Test** | Named OOD crash benchmark (Oct 10–11, 2025 >\$19B crypto liquidation, >14% BTC drop) | `RQ4`, `RQ5` | Open-trade reduction, slippage resilience, first-failing module |
| **Stage 4: Hash-Locked Forward Simulation** | Live market decisions SHA-256 hash-committed before settlement; zero hindsight adjustment | `RQ3`, `RQ5` | Out-of-sample net return, live CR, HITL latency (`< 1.5 s`) |
| **Ablation Ladder (5 Core + 1 Frontier)** | `B1: EMA+RSI` → `B2: Pure XGBoost` → `B3: Pure LLM` → `Ablation: S&D+XGBoost` → `Hybrid TPA-Agent` → `[Future P2: Mamba-2]` | `RQ1`–`RQ5` | Marginal value of spatial zones, LLM CoT, abstention (NAV), and SSM denoising |

> **Academic Integrity & Falsifiability Statement**: Expected benchmarks discussed across the proposal (e.g., win rate ~59.2%, Profit Factor ~1.94, Sharpe ~2.15, MDD `≤ 12%`, and `CR > 95%`) represent **hypothesized design targets** rather than completed empirical findings. By explicitly separating deterministic spatial geometry, calibrated statistical probability, constrained semantic reasoning, and counterfactual abstention auditing, Hybrid TPA-Agent transforms multi-module integration into a strictly falsifiable scientific hypothesis—explicitly permitting positive, null, or negative empirical findings that delineate the true operational boundary of LLM-assisted trading systems.

---

## References

[1] B. Lakshminarayanan, A. Pritzel, and C. Blundell, "Simple and scalable predictive uncertainty estimation using deep ensembles," in *Advances in Neural Information Processing Systems (NeurIPS)*, vol. 30, 2017.

[2] T. Chen and C. Guestrin, "XGBoost: A scalable tree boosting system," in *Proc. 22nd ACM SIGKDD Int. Conf. Knowledge Discovery and Data Mining (KDD '16)*, 2016, pp. 785–794.

[3] A. Brooks, *Reading Price Charts Bar by Bar: The Technical Analysis of Price Action for the Serious Trader*. Hoboken, NJ, USA: John Wiley & Sons, 2012.

[4] Securities and Exchange Board of India (SEBI), Department of Economic and Policy Analysis (DEPA), "Trading Behaviour of Individual Traders in the Equity Derivatives Segment (FY25–FY26)," Official Regulatory Study, Aug. 2026.

[5] A. Koviazin, T. Mudarisov, E. Polyachenko, and R. State, "Reproducibility in the TradingAgents Framework," in *Proc. 2026 Int. Conf. Artificial Intelligence and Fintech (ICAIF '26)*, ACM, Apr. 2026, pp. 365–370. doi: `10.1145/3800973.3801029`.

[6] FinForesight Authors, "FinForesight: Assessing Information Leakage and LLM Financial Prediction Capabilities," *arXiv preprint*, Nov. 2026.

[7] Reuters, "Crypto markets face severe liquidation event amid volatile trading conditions," News Report, Oct. 13, 2025.

[8] J. Almeida and T. C. Gonçalves, "Cryptocurrency market microstructure: A systematic literature review," *Annals of Operations Research*, 2023/2024. doi: `10.1007/s10479-023-05627-5`.

[9] C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, "On calibration of modern neural networks," in *Proc. 34th Int. Conf. Machine Learning (ICML)*, PMLR, vol. 70, 2017, pp. 1321–1330.

[10] Y. Xiao et al., "TradingAgents: Multi-Agents LLM Financial Trading Framework," *arXiv preprint*, 2024.

[11] B. T. Willard and R. Louf, "Efficient guided generation for large language models," *arXiv preprint* `arXiv:2307.09702`, 2023.

[12] A. Q. Jiang, A. Sablayrolles, A. Roux, A. Mensch, et al., "Mixtral of Experts," *arXiv preprint* `arXiv:2401.04088`, Jan. 2024.

[13] T. Dao and A. Gu, "Transformers are SSMs: Generalized models and efficient algorithms through structured state space duality," in *Proc. 41st Int. Conf. Machine Learning (ICML)* / `arXiv:2405.21060`, 2024.
