# DIC6 第一部分：深度學習十大成功路線脈絡、研究定位與論文章節整合

> **專題名稱**：**Hybrid TPA-Agent**（Hybrid Technical & Price Action Agent）  
> **中文題目**：結合確定性供需區、機器學習與大型語言模型之可靠短線交易輔助系統  
> **專題組員**：7115056027 陳柏安、7114056115 侯佳旻、7114068023 陳威碩、7114068027 陳沐德、7115068026 古富綿  
> **專案 GitHub**：`https://github.com/naz0914/IOT-DIC4.git`  
> **撰寫依據**：**DIC6 白板四大要求（Part 1 脈絡搞清楚、Part 2 定位自己的研究發展、Part 3 Article Summary Table、Part 4 MIT 網課互動）** ＋ **2020 A-Z SOP** ＋ **OpenSpec SDD**

---

## 📋 DIC6 完整作業檢核表（對齊老師白板與錄音重點）

| DIC6 白板與口述重點 | 對應本專案交付位置 | 狀態 |
| :--- | :--- | :---: |
| **Part 1｜脈絡搞清楚**：以 Top-Down 方式整理 **十大 AI / 深度學習成功路線（涵蓋 30+ 種技術與演進年份 1986–2027）**，回溯核心技術基礎知識並確認無採用小眾冷門技術 | **本報告第一章（1.1–1.4 節）** ＋ 視覺化資訊圖表 [`docs/DIC6_Infographic.png`](./DIC6_Infographic.png) | ✅ 完成 |
| **Part 2｜定位自己的研究發展（圓內座標 → 2026–2027 箭頭）**：界定 Hybrid TPA-Agent 之核心路徑、排除非核心路徑、提出三大 2026 前沿突破與論文章節增修稿（Intro / Related Work / Proposed Scheme + HITL 前端選型） | **本報告第一章（1.5 節）、第二章、第三章** ＋ [`DIC6_Part1_Hybrid_TPA_Agent_Path_and_Proposal.pdf`](./DIC6_Part1_Hybrid_TPA_Agent_Path_and_Proposal.pdf) | ✅ 完成 |
| **Part 3｜Article Summary Table（研究相關）＋ 深度討論 ＋ 不確定性與可靠性** | **本報告第二章 2.3 節** ＋ **第二部分報告** [`DIC6_Part2_Hybrid_TPA_Agent.pdf`](./DIC6_Part2_Hybrid_TPA_Agent.pdf) ＋ **第三部分報告** [`DIC6_Part3_Hybrid_TPA_Agent_Uncertainty_Reliability.pdf`](./DIC6_Part3_Hybrid_TPA_Agent_Uncertainty_Reliability.pdf) | ✅ 完成 |
| **繳交項目｜資訊圖表（老師規定）＋ 對話紀錄** | **第四章（高解析 2x PNG / HTML / AI 備選圖）** ＋ **第五章（AI 協作對話脈絡摘要）** | ✅ 完成 |

---

# 第一章、Top-Down 深度學習與 AI 十大成功路線脈絡與研究定位（1986–2027）

## 1.1 十大 AI / 深度學習成功路線全景圖（Top 10 Success Paths，涵蓋 34 種代表技術與年份）

依循課堂強調之 **Top-Down Approach（先打開全景技術地圖與演進目錄 → 標記各技術出現年份 → 再收斂至本專題落點）**，下表完整梳理 1986 年至 2027 年深度學習與現代 AI 領域之 **十大成功路線（`S1–S10`）**，涵蓋逾 30 種關鍵技術里程碑：

| 路線編號 | 成功路線名稱（Success Path） | 經典至前沿技術演進時間軸（含代表年份，共 34 種技術） | 本專題歸屬 |
| :---: | :--- | :--- | :---: |
| **`S1`** | **網路架構演進**<br>*(對應原 `P1` Network Architecture)* | MLP (1986) → LeNet (1998) → AlexNet (2012) → VGG (2014) → ResNet (2015) → ViT (2020) → KAN (2024) → **Sparse MoE & Hybrid Architecture (2024–2027)** | ⭐ **核心主路徑** |
| **`S2`** | **序列建模演進**<br>*(對應原 `P2` Sequential Modeling)* | RNN (1990) → LSTM (1997) → GRU (2014) → Attention (2014) → Transformer (2017) → S4 (2021) → Mamba (2023) → **Mamba-2 / Selective & Hybrid SSM (2024–2027)** | ⭐ **核心主路徑** |
| **`S3`** | **訓練最佳化演進**<br>*(對應原 `P3` Optimization)* | SGD (1951) → Momentum (1964) → Adam (2014) → AdamW (2017) → Mixed Precision / FP8 & Second-Order / Muon (2023–2027) | ❌ 非研究重心 |
| **`S4`** | **自監督與表徵學習**<br>*(對應原 `P4` Representation / SSL)* | Word2Vec (2013) → BERT (2018) → SimCLR (2020) → MAE (2021) → CLIP / Multimodal Foundation Pre-training (2021–2027) | ❌ 非研究重心 |
| **`S5`** | **生成式模型演進**<br>*(對應原 `P5` Generative Modeling)* | VAE (2013) → GAN (2014) → DDPM Diffusion (2020) → Latent Diffusion (2022) → **Flow Matching / Consistency Models (2023–2027)** | ❌ 非研究重心 |
| **`S6`** | **大語言模型與代理人推理**<br>*(LLM Reasoning & Agentic AI)* | GPT-3 Few-shot (2020) → Chain-of-Thought (2022) → ReAct & Tool Use (2022) → **FSM Constrained Decoding (2023)** → Multi-Agent Systems / TradingAgents (2024–2027) | ⭐ **核心協同路徑** |
| **`S7`** | **電腦視覺與多模態空間感知**<br>*(CV & 3D Perception)* | R-CNN / YOLO (2014–2016) → U-Net (2015) → NeRF (2020) → 3D Gaussian Splatting (2023) → Vision-Language-Action (2025–2027) | ❌ 非研究重心 |
| **`S8`** | **可信 AI、不確定性與校準**<br>*(Trustworthy & Uncertainty-Aware AI)* | Brier Score (1950) → Platt Scaling (1999) → Deep Ensembles (2017) → Temperature Scaling / ECE (2017) → **Point-in-Time Anti-Leakage & Selective Abstention (2025–2027)** | ⭐ **核心協同路徑** |
| **`S9`** | **強化學習與序列決策控制**<br>*(Reinforcement Learning)* | Q-Learning (1989) → DQN (2013) → PPO (2017) → RLHF (2022) → GRPO / Verifiable-Reward Reasoning RL (2024–2027) | ❌ 刻意不採純 RL 黑箱下單 |
| **`S10`** | **結構化表格學習與整合樹**<br>*(Tabular / Gradient Boosting)* | Decision Trees / CART (1984) → Random Forest (2001) → GBDT (2001) → **XGBoost (2016)** / LightGBM (2017) → Calibrated Tabular Hybrid Pipelines (2024–2027) | ⭐ **核心數值基底** |

---

## 1.2 Top-Down 基礎知識回溯檢核（Foundational Prerequisite Trace）

依循課堂示範方法（例如欲研究 2026 前沿的 Flow Matching 時，須先沿 `S5` 往回追溯至 2013 年的 VAE / Variational Autoencoder，檢驗基礎觀念是否扎實），本研究將 **Hybrid TPA-Agent** 所採用的四大關鍵技術逐一執行 **Top-Down 基礎回溯**：

1. **架構路線回溯（`S1` ＋ `S10`：為何採解耦混合架構 ＋ XGBoost ＋ Sparse MoE？）**
   - `2026–2027 Hybrid Architecture & Sparse MoE` ⬅ 回溯至 `2024 Mixtral SMoE` ⬅ `2017 Transformer` ⬅ `2015 ResNet` ⬅ `1986 MLP`。
   - 數值基底回溯：`2016 XGBoost`（二階泰勒展開與結構正則化）⬅ `2001 GBDT` ⬅ `1984 CART 決策樹`。
   - **基礎知識確認**：理解不同歸納偏置（Inductive Bias）之互補——決策樹極擅長表格特徵非線性切分但缺空間座標感知；MoE 透過稀疏路由壓低推理延遲但仍具生成隨機性；因此唯有系統層級解耦混合，才能兼顧 100% 精確數值風控與語意推理。
2. **序列路線回溯（`S2`：為何現階段用確定性視窗 ＋ 未來對接 Mamba-2？）**
   - `2026–2027 Selective / Hybrid SSM` ⬅ `2024 Mamba-2 (SSD)` ⬅ `2023 Mamba` ⬅ `2021 S4` ⬅ `2017 Transformer (O(N²))` ⬅ `2014 Attention / GRU` ⬅ `1997 LSTM` ⬅ `1990 RNN`。
   - **基礎知識確認**：理解 RNN 梯度消失 → LSTM 閘控記憶 → Transformer 全局注意力卻受困於 $\mathcal{O}(N^2)$ 與高頻雜訊過擬合 → Mamba-2 以狀態空間對偶達成線性 $\mathcal{O}(N)$ 且可「動態遺忘盤整雜訊、記住關鍵轉折」的演進邏輯。
3. **推理路線回溯（`S6`：為何導入 `temp=0` ＋ FSM 約束解碼而非純 Prompt？）**
   - `2026 Reliable Agentic AI` ⬅ `2024 TradingAgents (ACM 2026 揭露 9.0–9.4pp 變異)` ⬅ `2023 Outlines FSM Constrained Decoding` ⬅ `2022 Chain-of-Thought (CoT)` ⬅ `2020 Few-Shot Prompting`。
   - **基礎知識確認**：理解自由文字 Prompt 無法保證 API 層語法合規與數值穩定，必須透過詞彙表索引與有限狀態機 Logit Masking（約束解碼）搭配唯讀數值隔離，方能壓低變異並守住 `< 1.5s` 延遲預算。
4. **可靠性與不確定性回溯（`S8`：銜接本專題 DIC6 Part 3）**
   - `2026 PIT 防洩漏 + WAIT/NO_TRADE 拒答機制` ⬅ `2017 Deep Ensembles (Lakshminarayanan) & ECE (Guo)` ⬅ `1999 Platt Scaling` ⬅ `1950 Brier Score`。
   - **基礎知識確認**：區分不可縮減的隨機不確定性（Aleatoric）與可藉由領域知識/壓測揭露的認知不確定性（Epistemic），並確認未校準機率直接代入期望值公式將導致嚴重風控失真。

---

## 1.3 非主流／小眾技術避坑檢核（Mainstream vs. Niche Audit）

針對老師特別提醒的檢查點——**「確認專題沒有誤選不在十大成功路線中的冷門小眾技術，避免走進不會成功的死胡同」**——本團隊對系統所有元件進行逐一檢核：

| 本專題採用元件 | 對應十大成功路線 | 是否屬主流成功路線？ | 選型理由與避坑說明 |
| :--- | :---: | :---: | :--- |
| **XGBoost 條件勝率分類器** | `S10` 結構化表格學習 | ✅ 主流標準 | 表格特徵預測業界與學界公認標竿，低延遲（`< 5 ms`）且可完全重現。 |
| **Platt / Isotonic 機率校準 + Brier/ECE** | `S8` 可信與不確定性 AI | ✅ 主流標準 | 解決 ML 過度自信的核心標準方法，為正期望值風控奠定統計效度。 |
| **Sparse MoE + CoT + FSM 約束解碼** | `S1` + `S6` 混合架構／代理人 | ✅ 2026 主流前沿 | 解決純 LLM 延遲與隨機變異（9.0–9.4 pp）之最新主流工程解。 |
| **Selective SSM (Mamba-2) 對照插槽** | `S2` 序列建模前沿 | ✅ 2026 主流前沿 | ICML 2024 里程碑架構，直接突破 Transformer 在高頻時序的 $\mathcal{O}(N^2)$ 瓶頸。 |
| **Deterministic S&D Zone + HVN 引擎** | `S1` Hybrid Architecture 歸納偏置層 | ✅ 主流混合範式 | 屬領域確定性幾何演算法（非冷門黑箱模型），專門為 AI 提供 100% 可重現之空間座標與防幻覺邊界。 |
| **為何刻意排除純 RL (`S9`) 端到端下單？** | `S9` 強化學習（排除） | ⚠️ 本場景高風險 | 金融 5m/15m 市場極度非平穩且獎勵稀疏，純 RL 代理人在 OOD 暴跌（如 2025-10 清算事件）極易過擬合且缺乏人類可稽核之價格行為證據鏈，故改採可否證之解耦混合架構＋HITL 人工覆核。 |

---

## 1.4 金融交易 AI 應用匯流（2026 實證轉折點）

上述技術脈絡匯流至量化交易領域，歷經四代典範轉移：「第一代：規則型技術指標（滯後、無空間結構）」→「第二代：純 ML 表格模型（如 XGBoost，缺空間座標與情境）」→「第三代：純 LLM 多代理人（如 TradingAgents，具推理能力但受隨機性與幻覺困擾）」→「**第四代（2026 轉折點）：可重現、有時點控制（PIT）、數值與語意解耦之可靠混合架構**」。2026 年兩項實證——ACM ICAIF '26 揭露純 LLM 累積報酬標準差達 **9.0–9.4 個百分點**（Koviazin et al., 2026），以及 FinForesight（2026）揭露 **25/27 組**歷史比較存在資訊洩漏（PIT 控制後差距縮減 **76%**）——徹底驗證了單純疊加 LLM 無法保證金融決策可靠性。

---

## 1.5 Hybrid TPA-Agent 圓內座標與指向 2026–2027 前沿之三大箭頭

* **圓內核心座標**：精準落點於 **`S1（`P1` Hybrid Architecture）` × `S2（`P2` Sequential Modeling）` × `S6/S8/S10（Reliable Agentic & Calibrated Tabular AI）`** 之交集區；明確區隔於底層最佳化器（`S3`/`P3`）、大規模自監督預訓練（`S4`/`P4`）、影像/擴散生成（`S5`/`P5`）、3D 視覺（`S7`）與純黑箱 RL（`S9`）。
* **指向 2026–2027 前沿的三大延伸突破（圓外箭頭）**：
  1. **箭頭一｜抗隨機性與低延遲（對接 `S1`/`S6` 前沿）**：導入 **Sparse MoE 輕量推理模型**（Jiang et al., 2024）搭配 **`temperature = 0.0` ＋ FSM JSON Schema 約束解碼**（Willard & Louf, 2023），守住 LLM `800–1200 ms` 延遲預算（全管線 `< 1.5 s`），並將重複執行決策一致率推向 **`> 95%`**、數值違規降至 **`0%`**。
  2. **箭頭二｜高頻時序降噪升級（對接 `S2` 前沿）**：於 Layer 2 預留擴充介面，引入 **Selective SSM / Hybrid SSM（Mamba-2）**（Dao & Gu, 2024）作為進階時序特徵編碼器對照組，利用其「記住關鍵供需區轉折、遺忘盤整雜訊」與線性 $\mathcal{O}(N)$ 特性，實證檢驗深度序列模型是否能超越「確定性供需區 ＋ 校準 XGBoost」。
  3. **箭頭三｜抗洩漏與風控可靠性（對接 `S8` 2026 評估前沿）**：借鏡 FinForesight（2026）與 SEBI（2026），導入 **Point-in-Time（`bar.close_time <= t`）時點控制回測**、**2025 年 10 月 190 億美元加密貨幣強制清算壓力測試**，以及 **`WAIT/NO_TRADE` 反事實機會成本量化（LAR / NAV）**，將評估重心從「追求單次高報酬」升級為「驗證決策可靠性與適用邊界」。

```mermaid
flowchart LR
    subgraph Inner["圓內核心座標 (Top 10 Success Paths 精準定位)"]
        S1["S1 (P1) Network Architecture<br/>MLP→ResNet→Hybrid / MoE"]
        S2["S2 (P2) Sequential Modeling<br/>RNN→LSTM→Transformer→SSM"]
        S6810["S6/S8/S10 協同路徑<br/>CoT + 校準 XGBoost + PIT/不確定性"]
        CORE["<b>Hybrid TPA-Agent</b><br/>解耦式四層八模組混合架構"]
        S1 --> CORE
        S2 --> CORE
        S6810 --> CORE
    end

    subgraph Frontier["圓外延伸箭頭 (指向 2026–2027 前沿突破)"]
        F1["箭頭 1 (對接 S1/S6)<br/>Sparse MoE + Temp=0 + FSM 約束解碼<br/>一致率 >95% / 延遲 <1.5s / 幻覺 0%"]
        F2["箭頭 2 (對接 S2)<br/>Selective SSM / Mamba-2<br/>線性 O(N) 高頻時序降噪對照組"]
        F3["箭頭 3 (對接 S8 評估前沿)<br/>PIT 時點控制 + 2025-10 清算壓測<br/>+ WAIT/NO_TRADE 機會成本量化"]
    end

    CORE ==> F1
    CORE ==> F2
    CORE ==> F3
```

---

# 第二章、潛在採用技術選型與文獻綜述總表（Potential Techniques & Article Summary Table）

## 2.1 本專題潛在採用技術盤點與 Module 4.2 前端選型

| 系統層級與模組 | 現行基準技術（Core Stack） | 潛在升級 / 對照技術（2026–2027 前沿） | 採用動機與評估指標 |
| :--- | :--- | :--- | :--- |
| **Layer 1.2** 資料與時點守門 | WebSocket/REST OHLCV + PIT Guard (`close_time <= t`) | SHA-256 雜湊鎖定前瞻快照日誌 | 杜絕未來資訊洩漏（FinForesight, 2026），目標 PIT 洩漏 = `0 筆` |
| **Layer 2.1** 空間結構引擎 | $\mathcal{O}(N)$ 雙指針極值 + $\mathcal{O}(N \log B)$ Volume Profile HVN + S/R Flip | 動態流動性權重與多週期供需共振 | 位元級決定性重現，耗時 `< 15 ms` |
| **Layer 2.2** 勝率與時序引擎 | 校準後 **XGBoost**（Platt / Isotonic Calibration） | **Selective SSM / Mamba-2**（Dao & Gu, 2024）高頻降噪對照編碼器 | ROC-AUC、**Brier Score & ECE**、推論 `< 5 ms` |
| **Layer 3.2** 語意推理代理人 | LLM CoT（`temp=0.0`，唯讀 JSON）+ Price Action 規則庫 | **Sparse MoE**（Mixtral）＋ **FSM Constrained Decoding**（Outlines） | LLM 延遲 `800–1200 ms`，重複執行一致率 **`> 95%`**，語法錯率 **`0%`** |
| **Layer 4.1** 風控決策引擎 | ATR 動態 SL/TP、`RR >= 2.0`、含成本 $E^{\text{net}} > 0$、`WAIT/NO_TRADE` 三級降級 | 反事實避損率（LAR）與淨拒答價值（NAV）追蹤 | 扣除 0.04% Taker 手續費與滑點後 MDD **`≤ 12%`**，數值違規 **`0%`** |
| **Layer 4.2** 人工覆核前端 | JSON / Markdown 決策卡（HITL Confirmation） | **方案 A（首選）**：Next.js + TS + TradingView Lightweight Charts + Tailwind<br>**方案 B（快速原型）**：Streamlit + `streamlit-lightweight-charts` / Plotly | 交易員須於 `1.5 s` 內核對即時 K 線、供需區色塊、SL/TP、勝率與 CoT 證據鏈 |

### Module 4.2 人工覆核前端介面（HITL UI）兩方案對比

| 方案定位 | 推薦前端技術棧 | 核心優勢（對應本專題需求） | 適用情境 |
| :--- | :--- | :--- | :--- |
| **方案 A：首選**<br>*(實戰與作品集級)* | **Next.js (React) + TypeScript + TradingView Lightweight Charts + Tailwind CSS** | Canvas 60fps 零卡頓；原生支援 K 線與成交量，可精準疊加「供需區矩形」與「SL/TP 水平線」；支援 WebSocket/SSE 同步串流即時報價與 LLM CoT 推理文字，並寫入不可竄改覆核日誌。 | 追求專業交易終端質感、即時串流與完整人工覆核日誌 |
| **方案 B：快速原型**<br>*(課堂專題級)* | **Streamlit (Python) + `streamlit-lightweight-charts` / Plotly** | 與後端 Python（供需區引擎、XGBoost、LLM 風控）100% 同語言無縫銜接；內建滑桿可直接展示 $W_{\text{th}}$、$RR_{\text{th}}$、$k_{\text{ATR}}$ 敏感度分析與消融對比表。 | 開發時間緊迫（1–2 週交件）、全組以 Python 為主力 |

---

## 2.2 DIC6 Summary Table：技術脈絡與本專題落點總覽（`T1–T5`）

| 編號 | 技術維度 (Success Path) | 歷史技術脈絡 (1986–2025) | 本專題核心定位 (Hybrid TPA-Agent) | 2026–2027 前沿對接方向 |
| :---: | :--- | :--- | :--- | :--- |
| **T1** | **系統架構**<br>*(對應 `S1`/`P1` Hybrid Architecture)* | 單一規則指標 (1990s) → 純 ML 黑箱 (2010s) → 純 LLM 多代理人 (2024) | **四層八模組解耦混合架構**：確定性空間 ＋ XGBoost ＋ LLM ＋ 程式風控，將整合轉化為可否證假說 | **Hybrid Architecture + Sparse MoE + FSM Constrained Decoding**（一致率 `> 95%`、延遲 `< 1.5s`） |
| **T2** | **金融序列建模**<br>*(對應 `S2`/`P2` Sequential Modeling)* | ARIMA / GARCH → RNN / LSTM → Temporal Transformer ($\mathcal{O}(N^2)$) | `5m`/`15m` 非平穩 OHLCV 時序特徵處理，作為 Layer 2 空間與勝率輸入基礎 | **Selective SSM / Hybrid SSM（Mamba-2）** 作為高頻降噪與長序列 $\mathcal{O}(N)$ 對照編碼器 |
| **T3** | **表格機率與空間結構**<br>*(對應 `S10` & `S8`)* | Pivot Points / ZigZag → KDE 靜態線 → GBDT / XGBoost (2016) | **Layer 2 勝率與空間引擎**：雙指針 ＋ Volume Profile (HVN) 客觀化供需區，搭配 **Brier Score & ECE** 檢驗校準 | 動態供需區操作化規則與含摩擦成本淨期望值 $E^{\text{net}}_t$ |
| **T4** | **可重現代理人推理**<br>*(對應 `S6` & `S8`)* | Zero-shot → CoT (2022) → TradingAgents (2024) | **Layer 3 情境判讀**：結合價格行為知識庫進行結構化 CoT 推理，徹底隔離數值計算 | 回應 ACM 2026 重現性與 FinForesight 洩漏議題，導入 **PIT 時點控制**與跨輪一致率（CR）驗證 |
| **T5** | **風控約束與互動前端**<br>*(對應 `S8` 實戰落地)* | 固定點數停損 → 靜態回測指標 → 全自動黑箱下單 | **Layer 4 風控與介面**：程式化動態 SL/TP、`WAIT/NO_TRADE` 拒答機制、三級降級與 HITL 人工覆核 | 2025-10 極端清算事件壓測、反事實機會成本量化（LAR/NAV），以 **Lightweight Charts** 呈現證據鏈 |

---

## 2.3 Expanded Article Summary Table（14 篇經核實核心文獻綜述總表）

> 本表與 **DIC6 第二部分**（[`DIC6_Part2_Report.md`](./DIC6_Part2_Report.md)）及 **第三部分**（[`DIC6_Part3_Uncertainty_and_Reliability.md`](./DIC6_Part3_Uncertainty_and_Reliability.md)）完全對齊，涵蓋 AI 技術演進（`S1/S2/S6/S8/S10`）與金融領域實證。

| Ref. | Year | Path | Research Problem | AI / Technical Method | Domain / Benchmark Context | Key Findings | Limitations & Relevance to Hybrid TPA-Agent |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| **[1] Chen & Guestrin** | 2016 | `S10` | 大規模稀疏表格特徵之高效非線性建模 | **XGBoost**（二階近似梯度提升樹） | 公開大規模表格基準（KDD '16） | 兼顧高預測精度與低推論延遲（$\mathcal{O}(T \times D)$） | 缺空間座標與語意脈絡；用於 **Module 2.2** 並強制 Platt/Isotonic 校準。 |
| **[2] arXiv:2407.11786** | 2024 | `S10` | 加密貨幣短期價格走勢與波動預測 | **XGBoost Regressor** + 技術指標 | 歷史加密貨幣價格時間序列 | 梯度提升樹能捕捉指標與價格變動之非線性關係 | 缺乏供需空間表徵與不交易閘道；作為 **Baseline 2 (`Pure XGBoost`)** 參考。 |
| **[3] Vaswani et al.** | 2017 | `S2` | 序列建模長距離依賴與平行計算瓶頸 | **Transformer**（Multi-Head Attention） | 序列轉換基準（NeurIPS '17） | 全局注意力突破遞迴瓶頸，奠定現代 LLM 與序列基礎 | 複雜度 $\mathcal{O}(N^2)$ 且易對高頻雜訊過擬合，推動 `S2` 轉向線性 SSM。 |
| **[4] Dao & Gu (Mamba-2)** | 2024 | `S2` | 序列模型如何同時具備線性 $\mathcal{O}(N)$ 與硬體矩陣效率 | **Mamba-2 / Structured State Space Duality** | 長序列語言與時序建模（ICML '24） | 推理速度較初代 Mamba 快 **2–8×** 且維持線性 $\mathcal{O}(N)$ | 尚待加密高頻實測驗證；列為 **Layer 2 `S2` 前沿高頻降噪對照組**。 |
| **[5] Jiang et al. (Mixtral)** | 2024 | `S1` | 不犧牲推理品質前提下壓低 LLM 推論延遲 | **Sparse MoE**（8 專家 Top-2 路由） | 通用推理與程式基準（Mixtral 8x7B） | 47B 總參數僅啟用 **13B 活躍參數**，顯著降低延遲 | 仍須配合低溫與約束解碼；支撐 **Module 3.2 低延遲（`<1.2s`）MoE 選型**。 |
| **[6] Wei et al.** | 2022 | `S6` | 引導 LLM 執行多步驟複雜邏輯推理 | **Chain-of-Thought (CoT) Prompting** | 算術與符號推理基準（NeurIPS '22） | 透過中間推理步驟顯著提升邏輯判讀與可解釋性 | 自由文本 CoT 易數值幻覺；本系統限定於唯讀 JSON 價格行為審查。 |
| **[7] Willard & Louf (Outlines)** | 2023 | `S6` | 克服純 Prompt 無法保證 JSON Schema 合規之脆性 | **FSM-Based Constrained Decoding** | 結構化 JSON 與文法生成任務 | 預編譯詞彙遮罩實現 **100% 語法合規**且幾乎零延遲 | 僅保證語法合規；須搭配知識庫與確定性風控作為下游硬守門。 |
| **[8] Lakshminarayanan et al.** | 2017 | `S8` | 深度學習模型之預測不確定性估計與校準 | **Deep Ensembles** + Proper Scoring Rules | 分類與回歸不確定性基準（NeurIPS '17） | 建立非貝葉斯不確定性估計與 **Brier Score** 評核典範 | 奠定本專題 **Part 3 隨機/認知不確定性拆解與校準稽核**理論根基。 |
| **[9] Guo et al.** | 2017 | `S8` | 現代高容量模型之過度自信（Miscalibration）診斷 | **Temperature Scaling & ECE** | 深度網路校準基準（ICML '17） | 揭露高準確率不等於良好校準，確立 **ECE** 評量標準 | 支撐本專題於期望值計算前同步以 **BS + ECE** 檢驗 $W_t$ 校準品質。 |
| **[10] Xiao et al. (TradingAgents)** | 2024 | `S6` | 多角色 LLM 代理人協同金融交易決策 | **Multi-Agent LLM Framework + RAG** | 金融新聞、技術面與風控角色辯論 | 開創多角色生成式 AI 交易協作範式 | 缺乏確定性浮點數與空間感知；作為 **Baseline 3（純 LLM）**對照基準。 |
| **[11] Koviazin et al. (ACM ICAIF)** | 2026 | `S8` | 檢驗 LLM 多代理人交易框架之結果重現性 | Multi-Agent LLM（GPT-4o, Qwen3:30B） | 2025.5–7 Google 股票（ACM ICAIF '26） | $T=1$ 下累積報酬標準差達 **9.0–9.4 個百分點**，未顯著勝過買入持有 | 直接驅動本專題導入 **`temp=0`、數值解耦與一致率 `CR > 95%` (`RQ3`)**。 |
| **[12] FinForesight Authors** | 2026 | `S8` | 量化金融 LLM 之歷史記憶與檢索資訊洩漏 | LLM + RAG + **Point-in-Time (PIT)** | 中、美、港 1,119 任務、22 模型、27 組比較 | **25/27 組**歷史洩漏；PIT 後分數落差自 0.1203 降至 0.0285（縮減 **76%**） | 聚焦中長週期基本面；本系統內化其 **PIT 隔離 (`close_time <= t`)** 原則。 |
| **[13] Almeida & Gonçalves** | 2023/2024 | Domain | 系統統整加密貨幣微觀結構與交易成本摩擦 | 計量微觀結構系統性綜述（**138 篇**） | 全球加密貨幣現貨與衍生品文獻庫 | 揭示高頻雜訊、買賣價差與手續費滑點對淨報酬之決定性侵蝕 | 支撐捨棄 `1m` 週期並於淨期望值 $E^{\text{net}}_t$ 統一納入 **0.04% Taker ＋ 滑點**。 |
| **[14] Brooks (2012) & SEBI (2026)** | 2012 / 2026 | Domain | 裸 K 價格行為結構與散戶高頻衍生品虧損實證 | 價格行為理論（Brooks）＋ 官方大數據（SEBI） | 跨市場 K 線案例 ＋ 印度 FY26 **786 萬**帳戶 | 定義 S/R Flip/Pinbar/Sweep；SEBI 揭露 **87.7%** 虧損、連虧兩年續虧 **90–92%** | 主觀規則須客觀化（Layer 2.1）；監管實證直接催生 **`WAIT/NO_TRADE` (`RQ4`)**。 |

---

# 第三章、可直接納入期末專題之論文章節增修稿（Intro / Related Work / Proposed Scheme）

## 3.1 Introduction（增修納入版：對齊 2020 A-Z SOP G–L / A–F）

現代加密貨幣衍生品與日內短線市場具備 24/7 連續交易、高槓桿與高度非平穩性（Non-stationarity）。印度證券交易委員會（SEBI, 2026）針對 FY26 共 786 萬名個人衍生品交易者的監管報告指出，高達 **87.7%** 的交易者出現淨虧損，且五年連續交易者中僅 **0.5%** 每年獲利；同時，Reuters（2025 年 10 月）亦報導加密市場於兩日內急挫逾 14%、全市場槓桿強制平倉規模突破 **190 億美元**。上述實證揭示：**在高度不確定性的短線環境中，真正決定長期生存率的並非增加訊號頻率，而是具備嚴格風險約束、可追溯證據與強制「不交易（Abstention）」紀律的可靠決策系統。**

從 1986 年至 2027 年深度學習與 AI **十大成功路線（`S1–S10`）**的 Top-Down 技術脈絡觀之，與本專題最直接相關的兩大核心演進主軸分別為：**架構演進主軸（`S1`/`P1` Network Architecture）**由 MLP、CNN/ResNet 發展至 2026–2027 年的 **Sparse MoE 與 Hybrid Architecture（混合架構）**，主張以解耦分工取代單一端到端黑箱；**序列建模主軸（`S2`/`P2` Sequential Modeling）**由 RNN/LSTM 推進至 Transformer（Vaswani et al., 2017），並因 $\mathcal{O}(N^2)$ 瓶頸演進至線性複雜度 $\mathcal{O}(N)$ 之 **Selective SSM / Mamba-2**（Dao & Gu, 2024）。配合 **代理人推理（`S6`）**、**不確定性與校準（`S8`）**及 **結構化表格學習（`S10`）**之匯流，以及 2026 年 ACM ICAIF '26（純 LLM 報酬標準差達 9.0–9.4 pp）與 FinForesight（25/27 組歷史洩漏，PIT 縮減 76% 落差）兩項重磅實證，本研究將 **Hybrid TPA-Agent** 精準定位於 **`S1 × S2 × Reliable Agentic AI`** 交集區，正面解決高雜訊短線交易下「空間幾何計算、校準勝率估計、受約束語意推理與程式化風控」解耦後之決策重現性與淨期望值驗證問題。

## 3.2 Related Work（增修納入版：50% AI 演進與前沿 ＋ 50% 金融領域實證）

* **AI 技術演進（50% AI Technology）**：(1) **結構化表格學習與校準（`S10`/`S8`）**：XGBoost（Chen & Guestrin, 2016；arXiv:2407.11786）具低延遲非線性擬合優勢，但缺乏空間結構感知，且須依 Lakshminarayanan et al.（2017）與 Guo et al.（2017）進行 Brier Score 與 ECE 機率校準；(2) **序列建模前沿（`S2`）**：自 Transformer（2017）$\mathcal{O}(N^2)$ 瓶頸推進至 Mamba-2（Dao & Gu, 2024）線性 $\mathcal{O}(N)$ 選擇性狀態空間降噪；(3) **可重現代理人推理（`S1`/`S6`/`S8`）**：Sparse MoE（Jiang et al., 2024）與 FSM 約束解碼（Willard & Louf, 2023）提供低延遲、100% 語法合規推論基礎，正面回應 TradingAgents（Xiao et al., 2024；Koviazin et al., 2026）重現性危機與 FinForesight（2026）時點防洩漏要求。
* **金融領域知識（50% Domain Knowledge）**：Almeida & Gonçalves（2023/2024）統整 138 篇加密貨幣微觀結構研究，證實買賣價差與 0.04% Taker 手續費／滑點會迅速吞噬 1m 週期淨報酬；Brooks（2012）建立裸 K 價格行為理論（Pinbar、S/R Flip、Liquidity Sweep、ChoCh）但欠缺客觀程式規格；SEBI（2026）與 Reuters（2025-10）則從監管與極端清算兩端證明強制不交易閘道與壓力測試之必要性。

## 3.3 Proposed Scheme（增修納入版：四層八模組 ＋ 2026 前沿插槽 ＋ HITL 前端架構）

**Hybrid TPA-Agent** 建構四層八模組解耦混合管線（全管線不含網路等待 **`< 1.5 s`**）：
1. **Layer 1（輸入與 PIT 守門，`< 50 ms`）**：驗證 `R_tol <= 5%`、強制 `bar.close_time <= t` 時點隔離與 API 心跳監控。
2. **Layer 2（空間與校準機率引擎，`< 20 ms`）**：Module 2.1 以 $\mathcal{O}(N)$ 雙指針極值 ＋ $\mathcal{O}(N \log B)$ Volume Profile HVN 客觀化供需區與 `S/R Flip`；Module 2.2 以時序驗證集校準後之 XGBoost 輸出條件勝率 $W_t$（未過 $W_{\text{th}}$ 立即短路），並預留 **Selective SSM（Mamba-2）** 作為 `S2` 高頻降噪對照插槽。
3. **Layer 3（受約束語意推理，`800–1200 ms`）**：Module 3.2 採用 **Sparse MoE ＋ `temp=0.0` ＋ FSM JSON 約束解碼**，僅針對唯讀 JSON 特徵與 Module 3.1 價格行為規則庫執行多空結構驗證，**零數值覆寫權**。
4. **Layer 4（程式化風控與 HITL 覆核，`< 10 ms`）**：Module 4.1 執行多空動態 ATR 停損、反方向供需區停利、含 0.04% 費率與滑點之淨期望值 $E^{\text{net}}_t > 0$、三級異常降級與 `WAIT/NO_TRADE` 反事實追蹤；Module 4.2 採 **Next.js + TS + TradingView Lightweight Charts（首選 60fps）** 或 **Streamlit（快速原型）** 呈現完整證據鏈待交易員核准。

---

# 第四章、DIC6 資訊圖表（Infographic — 老師規定）

本報告同步交付三份資訊圖表資源（均已更新對齊 **十大成功路線 `S1–S10` ＋ Top-Down 基礎回溯**）：

1. **主圖｜高解析 2x Retina 零錯字資訊圖表（PNG）**：[`docs/DIC6_Infographic.png`](./DIC6_Infographic.png) — 100% 繁體中文零錯字、零裁切，可直接貼入簡報與論文報告。
2. **向量可編輯／PDF 列印原檔（HTML/SVG）**：[`docs/DIC6_Infographic.html`](./DIC6_Infographic.html)。
3. **AI 視覺海報備選版（JPG）**：[`docs/DIC6_Infographic_AI.jpg`](./DIC6_Infographic_AI.jpg)。

<div align="center">
  <img src="./DIC6_Infographic.png" alt="DIC6 Hybrid TPA-Agent 十大成功路線定位與 2026 前沿藍圖資訊圖表" width="100%" />
  <p><em>圖 4-1：DIC6 資訊圖表 — AI 十大成功路線定位（S1 × S2 × S6/S8/S10）、2026 前沿三大突破、四層八模組解耦架構與 Module 4.2 HITL 前端選型</em></p>
</div>

---

# 第五章、AI 協作對話脈絡摘要（Deliverable 1：對話繳交附件）

1. **Step 1｜專案環境對接與現況盤點**：同步 GitHub 專案庫（`IOT-DIC4.git`），核對 `DESIGN.md`、`docs/introduction.md`、`docs/related-work.md` 與 `docs/references.md`。
2. **Step 2｜白板 Part 1 & Part 2 對齊（十大成功路線 ＋ 基礎回溯 ＋ 避坑檢核）**：依循老師白板與 Top-Down 指導方法，完整梳理 1986–2027 十大 AI 成功路線（34 種技術與年份），完成本專題核心技術之基礎知識回溯與主流／小眾避坑檢核，並鎖定圓內座標與指向 2026–2027 之三條前沿箭頭。
3. **Step 3｜白板 Part 3 深化（Article Summary Table ＋ 深度討論 ＋ 不確定性與可靠性）**：完成 14 篇查核文獻總覽表、5,000 字深度學術討論（[`DIC6_Part2_Report.md`](./DIC6_Part2_Report.md)）與 IEEE 規格不確定性／校準／可靠性專章（[`DIC6_Part3_Uncertainty_and_Reliability.md`](./DIC6_Part3_Uncertainty_and_Reliability.md)）。
4. **Step 4｜全套 PDF / Word / 資訊圖表產製與版本控管**：三部分皆完成視覺逐頁檢核之 A4 PDF、可編輯 `.docx` 與 2x 高解析零錯字資訊圖表並自動推送至 GitHub。
