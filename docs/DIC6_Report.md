# DIC6 專題研究報告：深度學習技術演進路徑、潛在技術選型與論文章節整合

> **專題名稱**：**Hybrid TPA-Agent**（Hybrid Technical & Price Action Agent）  
> **中文題目**：結合確定性供需區、機器學習與大型語言模型之可靠短線交易輔助系統  
> **專題組員**：7115056027 陳柏安、7114056115 侯佳旻、7114068023 陳威碩、7114068027 陳沐德、7115068026 古富綿  
> **專案 GitHub**：`https://github.com/naz0914/IOT-DIC4.git`  
> **撰寫依據**：2020 A-Z SOP 學術寫作規範、OpenSpec 規格驅動開發（SDD）與 **DIC6 課程繳交要求**

---

## 📋 DIC6 作業要求與繳交檢核表（Submission Checklist）

| DIC6 要求項目 | 對應本報告章節 / 交付檔案 | 狀態 |
| :--- | :--- | :---: |
| **任務 1**：Identify which success path for AI techniques | **第一章**（1986–2027 深度學習五大路徑 `P1–P5` 判別、`P1 × P2` 圓內定位與 2026 前沿三大箭頭） | ✅ 完成 |
| **任務 2**：Find potential techniques for you to use & Article Summary Table | **第二章**（核心與 2026 前沿潛在技術選型、前端 HITL 選型評比、`T1–T5` 總覽表與 **12 篇核實文獻 Article Summary Table**） | ✅ 完成 |
| **繳交 1**：對話（AI 協作探索紀錄） | **第五章**（對話脈絡與收斂決策摘要，可直接附於完整對話紀錄首頁） | ✅ 完成 |
| **繳交 2a**：Part of Intro / Related Work / Proposed Scheme for Final Project | **第三章**（可直接併入期末專題論文之 Intro、Related Work、Proposed Scheme 完整增修稿） | ✅ 完成 |
| **繳交 2b**：Article Summary Table | **第二章 2.3 節**（含 AI 技術演進、2026 前沿方法與金融領域實證） | ✅ 完成 |
| **繳交 2c**：資訊圖表（老師規定） | **第四章** ＋ 高解析零錯字主圖 [`docs/DIC6_Infographic.png`](./DIC6_Infographic.png) ＋ 可列印向量源檔 [`docs/DIC6_Infographic.html`](./DIC6_Infographic.html) ＋ AI 視覺海報備選版 [`docs/DIC6_Infographic_AI.jpg`](./DIC6_Infographic_AI.jpg) | ✅ 完成 |

---

# 第一章、AI 技術成功路徑識別（Identify AI Success Path, 1986–2027）

## 1.1 深度學習與金融 AI 技術演進脈絡

回顧 1986 年至 2027 年深度學習與金融人工智慧的技術版圖，與高頻短線加密貨幣交易輔助最直接相關的演進可梳理為兩條核心技術主軸，並於 2026 年匯流至「可靠性與可重現性」的實證轉折點：

1. **架構演進主軸（`P1` Network Architecture）**：從早期多層感知器與卷積神經網路（MLP → LeNet → AlexNet → VGG → ResNet），進展至打破單一空間歸納偏置的 ViT 與 KAN；進入 2026–2027 年，業界與學界不再盲目追求單一端到端萬能黑箱模型，而是全面轉向 **MoE（Mixture of Experts，混合專家）與 Hybrid Architecture（混合架構）**，強調不同專長子模組之解耦分工與稀疏低延遲運算。
2. **序列建模主軸（`P2` Sequential Modeling）**：從 RNN、LSTM、GRU 演進至 Attention 與 Transformer（Vaswani et al., 2017），成功建模長距離相依性；然而面對高頻、長序列且高雜訊的 5m/15m 金融 K 線時，Transformer 的 $\mathcal{O}(N^2)$ 複雜度與全局注意力對雜訊過度敏感的特性成為瓶頸，促使 2024–2027 技術前沿轉向具備選擇性記憶與線性複雜度 $\mathcal{O}(N)$ 的 **Selective SSM / Hybrid SSM（如 Mamba-2）**（Dao & Gu, 2024）。
3. **金融交易 AI 應用匯流（2026 實證轉折點）**：量化交易系統依序歷經「第一代：規則型技術指標（滯後、無空間結構）」→「第二代：純表格機器學習（如 XGBoost，缺空間座標與市場脈絡）」→「第三代：純 LLM 多代理人（如 TradingAgents，具情境推理但飽受生成隨機性與數值幻覺困擾）」。2026 年兩項關鍵實證——ACM ICAIF '26 之 TradingAgents 重現性研究（Koviazin et al., 2026）揭露 `temperature=1` 下累積報酬標準差高達 **9.0–9.4 個百分點**，以及 FinForesight（2026）揭露 **25/27 組**歷史比較存在資訊洩漏——共同宣示金融 AI 的研究重心已正式邁入**「可重現、嚴格時點控制（PIT）、數值與語意解耦」**的第四代混合架構階段。

## 1.2 Hybrid TPA-Agent 在五大 AI 成功路徑（`P1–P5`）中的核心座標

為避免盲目套用不適配的深度學習技術，本研究以**技術版圖圓內定位**與**排除判準**兩層次，精準錨定本專題之 AI 成功路徑：

| AI 技術成功路徑 | 經典演進脈絡 | 是否為本專題核心路徑？ | 歸屬與取捨理由（對應 Hybrid TPA-Agent 問題本質） |
| :--- | :--- | :---: | :--- |
| **`P1` Network Architecture** | MLP → CNN/ResNet → ViT/KAN → **MoE / Hybrid Architecture** | ✅ **核心主路徑** | 本系統摒棄端到端黑箱，採「四層八模組解耦混合架構」（確定性空間引擎 ＋ XGBoost ＋ LLM CoT ＋ 程式化風控），並對接 **MoE + Constrained Decoding** 以兼顧延遲（`< 1.5s`）與一致率（`> 95%`）。 |
| **`P2` Sequential Modeling** | RNN → LSTM/GRU → Transformer → **Selective SSM (Mamba-2)** | ✅ **核心主路徑** | 處理 `BTC/USDT`、`ETH/USDT` 之 `5m`/`15m` 高頻非平穩 OHLCV 時間序列；現行以確定性供需區萃取結構特徵，前沿對接 **Mamba-2** 作為線性 $\mathcal{O}(N)$ 高頻降噪對照編碼器。 |
| **`P3` Optimization** | SGD → Momentum → Adam/AdamW → Second-Order / Muon | ❌ 非核心路徑 | 本專題聚焦金融決策可靠性、機率校準與風險約束，而非底層神經網路梯度最佳化演算法創新。 |
| **`P4` Representation / SSL** | Word2Vec → BERT → SimCLR/MAE → Foundation Pre-training | ❌ 非核心路徑 | 不以大規模金融語料自監督預訓練或通用基礎模型表徵學習為目標，而是直接利用既有預訓練 LLM 執行受約束語意複核。 |
| **`P5` Generative / Diffusion** | VAE → GAN → Diffusion / Flow Matching | ❌ 非核心路徑 | 本專題處理結構化盤面決策（`APPROVED` / `WAIT/NO_TRADE`）與確定性數值風控，不涉及影像、音訊或合成 K 線擴散生成。 |

> **核心定位結論（圓內座標）**：Hybrid TPA-Agent 精準落點於 **`P1（Hybrid Architecture）` × `P2（Sequential Modeling）` × `Reliable Agentic AI`** 之三方交集區。

## 1.3 指向 2026–2027 前沿的三大延伸突破（圓外箭頭）

立基於上述圓內定位，本專題規劃三條直指 2026–2027 技術前沿的演進箭頭：

1. **箭頭一｜抗隨機性與低延遲（對接 `P1` 前沿）**：針對 Koviazin et al.（2026）指出純 LLM 代理人跨次執行變異過大（9.0–9.4 pp）之致命痛點，導入 **Sparse MoE 輕量推理模型**（Jiang et al., 2024）搭配 **`temperature = 0.0` 與有限狀態機（FSM）JSON Schema 約束解碼（Constrained Decoding）**（Willard & Louf, 2023），確保語意推理延遲鎖定於 `800–1200 ms`（全管線 `< 1.5 s`），同時將重複執行決策一致率推向 **`> 95%`** 且維持 **0% 數值幻覺**。
2. **箭頭二｜高頻時序降噪升級（對接 `P2` 前沿）**：針對 `5m`/`15m` 加密貨幣 K 線充斥微觀盤整雜訊之特性，於 Layer 2 預留擴充介面，引入 **Selective SSM / Hybrid SSM（如 Mamba-2）**（Dao & Gu, 2024）作為進階深度時序特徵編碼器對照組，利用其輸入依賴的選擇性狀態更新機制（「記住關鍵供需轉折、遺忘無效震盪雜訊」）與線性複雜度 $\mathcal{O}(N)$，以可否證實驗檢驗純深度時序模型能否超越「確定性供需區 ＋ 校準 XGBoost」。
3. **箭頭三｜抗洩漏與風控可靠性（對接 2026 金融 AI 評估前沿）**：借鏡 FinForesight（2026）之資訊洩漏實證與 SEBI（2026）87.7% 散戶虧損警訊，全面導入 **Point-in-Time（`bar.close_time <= t`）時點隔離回測**、**2025 年 10 月 190 億美元加密貨幣強制清算極端壓力測試**，以及 **`WAIT/NO_TRADE` 拒答機制反事實機會成本量化**，將評估典範從「追求單次高報酬」升級為「驗證決策可靠性與失效邊界」。

```mermaid
flowchart LR
    subgraph Inner["圓內核心座標 (1986–2025 技術累積)"]
        P1["P1 Network Architecture<br/>(MLP→ResNet→Hybrid)"]
        P2["P2 Sequential Modeling<br/>(RNN→LSTM→Transformer)"]
        RAA["Reliable Agentic AI<br/>(確定性空間 + 校準 ML + 程式風控)"]
        CORE["<b>Hybrid TPA-Agent</b><br/>P1 × P2 × Reliable Agentic AI"]
        P1 --> CORE
        P2 --> CORE
        RAA --> CORE
    end

    subgraph Frontier["圓外延伸箭頭 (2026–2027 前沿突破)"]
        F1["箭頭 1 (對接 P1)<br/>MoE + Temp=0 + JSON 約束解碼<br/>一致率 >95% / 延遲 <1.5s"]
        F2["箭頭 2 (對接 P2)<br/>Selective SSM / Mamba-2<br/>O(N) 高頻降噪對照組"]
        F3["箭頭 3 (對接金融評估前沿)<br/>PIT 時點隔離 + 2025-10 清算壓測<br/>+ WAIT/NO_TRADE 機會成本量化"]
    end

    CORE ==> F1
    CORE ==> F2
    CORE ==> F3
```

---

# 第二章、潛在採用技術選型與文獻綜述總表（Potential Techniques & Article Summary Table）

## 2.1 本專題潛在採用技術盤點與評估

下表統整 Hybrid TPA-Agent 於各系統層級之**現行核心採用技術**與**2026–2027 潛在升級技術**：

| 系統層級與模組 | 現行基準技術（Core Stack） | 潛在升級 / 對照技術（Potential Techniques） | 採用動機與評估指標 |
| :--- | :--- | :--- | :--- |
| **Layer 1.2** 資料與時點守門 | WebSocket/REST OHLCV + PIT Guard (`close_time <= t`) | 時序特徵快取與雜湊鎖定前瞻日誌（SHA-256 Snapshot） | 杜絕未來資訊洩漏（FinForesight, 2026），目標 PIT 洩漏 = `0 筆` |
| **Layer 2.1** 空間結構引擎 | $\mathcal{O}(N)$ 雙指針極值 + $\mathcal{O}(N \log B)$ Volume Profile HVN + S/R Flip 狀態機 | 動態流動性權重衰減與多週期（`5m`/`15m`/`1h`）供需共振 | 位元級決定性重現，耗時 `< 15 ms` |
| **Layer 2.2** 勝率與時序引擎 | 校準後 **XGBoost**（Platt / Isotonic Calibration） | **Selective SSM / Mamba-2**（Dao & Gu, 2024）作為進階時序特徵編碼器對照組 | ROC-AUC、**Brier Score** 機率校準度、推論 `< 5 ms`；檢驗深度時序模型能否超越表格樹模型 |
| **Layer 3.2** 語意推理代理人 | LLM CoT（`temp=0.0`，唯讀 JSON 證據鏈）+ Price Action 規則庫 | **Sparse MoE**（如 Mixtral / 輕量 MoE）＋ **FSM Constrained Decoding**（Outlines, Willard & Louf, 2023） | 將 LLM 延遲壓於 `800–1200 ms`，重複執行一致率 **`> 95%`**，JSON 語法錯誤率 **`0%`** |
| **Layer 4.1** 風控決策引擎 | ATR 動態 SL/TP、`RR >= 2.0`、正期望值 $E > 0$、`WAIT/NO_TRADE` 閘道與三級降級 | `WAIT/NO_TRADE` 反事實機會成本追蹤與極端波動熔斷 | 扣除 0.04% Taker 手續費與滑點後 MDD **`≤ 12%`**，數值違規 **`0%`** |
| **Layer 4.2** 人工覆核前端 | JSON / Markdown 決策卡（HITL Confirmation） | **方案 A（首選）**：Next.js + TS + TradingView Lightweight Charts + Tailwind CSS<br>**方案 B（快速原型）**：Streamlit + `streamlit-lightweight-charts` / Plotly | 交易員須於 `1.5 s` 內核對即時 K 線、供需區色塊、SL/TP 線、XGBoost $W$ 與 LLM CoT 證據鏈 |

### Module 4.2 人工覆核前端介面（HITL UI）兩方案深度選型建議

由於 Hybrid TPA-Agent 明確定位為 **Human-in-the-Loop（人機協同）** 而非全自動黑箱下單，前端必須清楚呈現「可稽核證據鏈」供交易員核准或維持 `WAIT/NO_TRADE`。建議依實作時程與團隊技術棧擇一採用：

| 方案定位 | 推薦前端技術棧 | 核心優勢（對應本專題需求） | 適用情境 |
| :--- | :--- | :--- | :--- |
| **方案 A：首選**<br>*(實戰與作品集級)* | **Next.js (React) + TypeScript + TradingView Lightweight Charts + Tailwind CSS** | 1. Canvas 硬體加速渲染 60fps 零卡頓，原生支援 K 線與成交量。<br>2. 可透過 Series Primitives 精準疊加「未回測供需區矩形色塊」與「Entry / SL / TP 水平價位線」。<br>3. 支援 WebSocket / SSE 同步串流即時報價與 Layer 3.2 LLM CoT 推理文字，並寫入不可竄改人工覆核日誌。 | 追求專業交易終端質感、完整即時串流與可追溯人工覆核紀錄 |
| **方案 B：快速原型**<br>*(課堂專題級)* | **Streamlit (Python) + `streamlit-lightweight-charts` / Plotly** | 1. 與後端（Python 供需區引擎、XGBoost、風控引擎）100% 同語言零介面序列化成本。<br>2. 內建側邊欄滑桿，可於口頭報告現場即時展示 $W_{\min}$、$RR_{\min}$、$k_{\text{ATR}}$ 敏感度分析與消融實驗對比表。 | 開發時程緊迫（1–2 週內交件）、全組開發主力集中於 Python 生態 |

---

## 2.2 DIC6 Summary Table：技術脈絡與本專題落點總覽（`T1–T5`）

| 編號 | 技術維度 (Path) | 歷史技術脈絡 (1986–2025) | 本專題核心定位 (Hybrid TPA-Agent) | 2026–2027 前沿對接方向 |
| :---: | :--- | :--- | :--- | :--- |
| **T1** | **系統架構**<br>*(對應 `P1` Hybrid Architecture)* | 單一規則指標 (1990s) → 純 ML 黑箱 (2010s) → 純 LLM 多代理人 (2024) | **四層八模組解耦混合架構**：確定性空間 ＋ XGBoost ＋ LLM ＋ 程式風控，將整合轉化為可否證假說 | **Hybrid Architecture + Sparse MoE + Constrained Decoding**（鎖定決策一致率 `> 95%`、延遲 `< 1.5s`） |
| **T2** | **金融序列建模**<br>*(對應 `P2` Sequential Modeling)* | ARIMA / GARCH → RNN / LSTM → Temporal Transformer ($\mathcal{O}(N^2)$) | `5m`/`15m` 非平穩 OHLCV 時序特徵處理，作為 Layer 2 空間結構與條件勝率輸入基礎 | **Selective SSM / Hybrid SSM（Mamba-2）** 作為高頻降噪與長序列 $\mathcal{O}(N)$ 對照編碼器 |
| **T3** | **表格機率與空間結構** | Pivot Points / ZigZag → KDE 靜態線 → GBDT / XGBoost (2016) | **Layer 2 勝率與空間引擎**：雙指針 ＋ Volume Profile (HVN) 客觀化供需區，搭配 **Brier Score** 檢驗機率校準 | 動態供需區操作化規則與時序校準機率模型 |
| **T4** | **可重現代理人推理** | Zero-shot Prompting → Chain-of-Thought (2022) → TradingAgents (2024) | **Layer 3 情境判讀**：結合價格行為知識庫進行結構化 CoT 推理，徹底隔離浮點數值計算 | 回應 ACM 2026 重現性與 FinForesight 洩漏議題，導入 **Point-in-Time 時點控制**與重複執行分布驗證 |
| **T5** | **風控約束與互動前端** | 固定點數停損 → 靜態回測指標 → 全自動黑箱下單 | **Layer 4 風控與介面**：程式化動態 SL/TP、`WAIT/NO_TRADE` 拒答機制與 HITL 人工覆核 | 2025-10 極端清算事件壓力測試、拒答機會成本量化，並以 **Lightweight Charts** 呈現可追溯證據鏈 |

---

## 2.3 Expanded Article Summary Table（DIC6 完整文獻綜述總表）

> 本表彙整 **12 篇經核實之核心文獻**，涵蓋深度學習演進路徑（`P1`/`P2`）、2026 前沿可靠代理人方法，以及金融市場微觀結構與實證監管資料，作為本專題技術選型與實驗對照之學術依據（所有文獻均經查核，未虛構任何 DOI 或未執行之數據）。

| Ref. | Year | Path / Category | Research Problem | AI / Technical Method | Domain / Evaluation Context | Key Findings | Limitations & Relevance to Hybrid TPA-Agent |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **[1] Chen & Guestrin** | 2016 | `P1` / Tabular ML | 大規模稀疏表格特徵之高效非線性分類與回歸 | **XGBoost**（二階近似梯度提升樹） | 公開大規模基準資料集（Higgs, Allstate 等） | 兼顧高預測精度與極低推論延遲（$\mathcal{O}(T \times D)$），適合結構化特徵 | 本身缺乏空間座標與語意脈絡；本系統用於 **Module 2.2** 並強制搭配 Platt/Isotonic 機率校準（Brier Score）。 |
| **[2] arXiv:2407.11786** | 2024 | `P1` / Financial ML | 加密貨幣短期價格走勢與波動預測 | **XGBoost Regressor** + 技術指標 | 歷史加密貨幣價格時間序列（EMA, MACD, RSI） | 梯度提升樹能捕捉技術指標與加密貨幣短期報酬之非線性關聯 | 缺乏不連續供需空間表徵、交易摩擦模型與不交易機制；作為本專題 **Baseline 2 (`Pure XGBoost`)** 參考。 |
| **[3] Vaswani et al.** | 2017 | `P2` / Sequential | 序列轉換任務之長距離依賴建模與平行訓練瓶頸 | **Transformer**（Multi-Head Self-Attention） | 機器翻譯與通用序列建模基準 | 捨棄遞迴結構、以全局注意力解決長距離依賴，奠定現代序列與 LLM 基礎 | 注意力複雜度為 $\mathcal{O}(N^2)$ 且易受高頻雜訊干擾，推動本專題在 `P2` 前沿轉向檢驗線性 SSM。 |
| **[4] Dao & Gu (Mamba-2)** | 2024 | `P2` / Frontier SSM | 序列模型如何同時具備線性計算複雜度與硬體矩陣運算效率 | **Structured State Space Duality (SSD) / Mamba-2** | 長序列語言與時序建模（ICML 2024） | 證明結構化 SSM 與線性注意力對偶性，推理速度較初代 Mamba 快 **2–8×** 並維持 $\mathcal{O}(N)$ 複雜度 | 尚需在加密貨幣 `5m`/`15m` 高雜訊盤面檢驗實戰增益；列為本專題 **Layer 2 `P2` 前沿對照編碼器**。 |
| **[5] Jiang et al. (Mixtral)** | 2024 | `P1` / Frontier MoE | 如何在不犧牲推理能力下大幅降低大型語言模型推論延遲 | **Sparse Mixture-of-Experts (SMoE)**（8 專家 Top-2 路由） | 通用推理、程式碼與多語言基準（Mixtral 8x7B） | 47B 總參數僅啟用 **13B 活躍參數**，推理品質比肩更大型稠密模型同時顯著降延遲 | 仍需搭配溫度控制與約束解碼防止金融輸出變異；支撐本專題 **Module 3.2 低延遲（`<1.2s`）MoE 選型**。 |
| **[6] Wei et al.** | 2022 | `P1` / Agentic Reasoning | 如何引導大型語言模型執行多步驟複雜邏輯推理 | **Chain-of-Thought (CoT) Prompting** | 算術、常識與符號推理基準（NeurIPS 2022） | 透過中間推理步驟顯著提升多步邏輯判讀表現與可解釋性 | 自由文本 CoT 易發生數值幻覺與格式漂移；本系統將 CoT 限定於唯讀 JSON 價格行為證據鏈驗證。 |
| **[7] Willard & Louf (Outlines)** | 2023 | `P1` / Frontier Decoding | 克服純 Prompt 無法保證 LLM 輸出嚴格符合 JSON Schema 的脆性 | **FSM-Based Constrained Decoding**（詞彙表索引 ＋ Logit Masking） | 結構化 API、JSON 與正則文法生成任務 | 以有限狀態機預編譯詞彙遮罩，實現 **100% 語法合規**且幾乎零額外推論延遲 | 僅約束語法結構、不保證金融邏輯正確性；本系統結合規則庫與確定性風控作為下游硬守門。 |
| **[8] Koviazin et al. (ACM ICAIF)** | 2026 | Eval / Reproducibility | 評估 LLM 多代理人交易框架（TradingAgents）跨次執行之重現性 | Multi-Agent LLM（GPT-4o, Qwen3）角色辯論 | 股票歷史行情與新聞文本（三個月回測） | `temperature=1` 下三個月累積報酬標準差達 **9.0–9.4 個百分點**；部分推理模型忽略溫度設定 | 揭示純 LLM 直接產出交易數值的高隨機性風險；直接催生本系統 **`temp=0`、數值解耦與一致率 `>95%` (`RQ3`)** 設計。 |
| **[9] FinForesight Authors** | 2026 | Eval / Anti-Leakage | 量化金融預測 LLM 之歷史記憶與無約束檢索資訊洩漏 | LLM + RAG / Deep Research + **Point-in-Time (PIT)** 過濾 | 美股、A 股、港股 **27 組**時間比較、**22 種**模型 | **25/27 組**歷史題目因記憶洩漏分數虛高；加入嚴格 PIT 與洩漏過濾後落差縮減 **76%** | 聚焦中長週期基本面預測，未涵蓋高頻 K 線幾何；本系統將其 PIT 準則內化為 **Module 1.2 `close_time <= t`** 鐵律。 |
| **[10] Almeida & Gonçalves** | 2023/2024 | Domain / Microstructure | 系統性統整加密貨幣市場微觀結構與交易成本摩擦 | 計量微觀結構系統性綜述（涵蓋 **138 篇**研究） | 全球加密貨幣現貨與衍生品交易所文獻庫 | 揭露高頻非平穩性、買賣價差與手續費滑點對日內淨報酬的決定性侵蝕 | 屬文獻綜述、未提出混合代理人原型；支撐本系統捨棄 `1m` 高雜訊週期並統一扣除 **0.04% Taker 費率 ＋ 滑點**。 |
| **[11] Brooks** | 2012 | Domain / Price Action | 裸 K 價格行為與機構供需失衡結構判讀 | 專家經驗規則體系（非 AI 實作） | 跨金融市場歷史 K 線實戰案例 | 系統化定義 Pinbar 被動吸收、S/R Flip、Liquidity Sweep 與次級結構反轉（ChoCh） | 高度依賴主觀經驗、缺乏程式規格與統計驗證；本系統於 **Module 2.1 與 3.1** 將其客觀化與規格化。 |
| **[12] SEBI (DEPA)** | 2026 | Domain / Risk Behavior | 統計大規模個人衍生品交易者之行為模式與長期損益分布 | 官方監管大數據實證統計 | 印度 FY25–FY26 股票衍生品市場 **786 萬**個人帳戶 | FY26 達 **87.7%** 個人交易者淨虧損；連續五年交易僅 **0.5%** 年年獲利；連虧兩年者續虧達 **90–92%** | 樣本為印度股票衍生品，外推至加密貨幣比例須重新驗證；直接催生本系統 **`WAIT/NO_TRADE` 強制不交易機制 (`RQ4`)**。 |

---

# 第三章、可直接納入期末專題之論文章節增修稿（Part of Intro / Related Work / Proposed Scheme）

> 本章提供已對齊本專案 [`docs/introduction.md`](./introduction.md)、[`docs/related-work.md`](./related-work.md) 與 [`DESIGN.md`](../DESIGN.md) 之**可直接貼入期末專題論文／提案**的三大核心章節增修內容，完整融合 DIC6 的深度學習演進脈絡（`P1`/`P2`）、2026 前沿對接與 Module 4.2 前端選型。

---

## 3.1 Introduction（增修納入版：融入深度學習演進脈絡與 2026 轉折點）

### A. 研究動機與問題迫切性（Attention Getter）
現代加密貨幣衍生品與日內短線市場具備 24/7 連續交易、高槓桿與高度非平穩性（Non-stationarity），交易者在海量微觀雜訊與極端流動性衝擊下極易陷入認知過載與情緒偏誤。印度證券交易委員會（SEBI, 2026）針對 FY26 共 786 萬名個人衍生品交易者的監管實證指出，高達 **87.7%** 的交易者出現淨虧損，且五年連續交易者中僅 **0.5%** 能每年穩定獲利；另一方面，加密市場亦於 2025 年 10 月發生兩日內 BTC 重挫逾 14%、全市場強制清算逾 **190 億美元**的極端流動性事件（Reuters, 2025）。上述事實共同揭示：**在高度不確定性的短線市場中，真正決定生存率的並非產出更多交易訊號，而是具備嚴格風險約束、可追溯證據與強制「不交易（Abstention）」機制的可靠決策系統。**

### B. 深度學習與金融 AI 技術演進背景（Background & AI Success Path Positioning）
從 1986 年至 2027 年的深度學習技術版圖觀之，與本專題最直接相關的演進聚焦於兩大成功路徑：**架構演進主軸（`P1` Network Architecture）**由早期 MLP 與 CNN/ResNet 發展至 2026–2027 年的 **MoE（混合專家）與 Hybrid Architecture（混合架構）**，強調不同專長模組之解耦協作而非單一萬能黑箱；**序列建模主軸（`P2` Sequential Modeling）**則由 RNN/LSTM 推進至 Transformer（Vaswani et al., 2017），並因 $\mathcal{O}(N^2)$ 複雜度在高頻雜訊時序上的瓶頸，於 2024–2027 年演進至具選擇性記憶與線性複雜度 $\mathcal{O}(N)$ 的 **Selective SSM / Hybrid SSM（如 Mamba-2）**（Dao & Gu, 2024）。

這兩條技術主軸正匯流至金融交易 AI 的實證轉折點：量化輔助系統歷經第一代規則指標（滯後、無空間感）、第二代純表格 ML（如 XGBoost，缺空間座標與市場脈絡）與第三代純 LLM 多代理人（如 TradingAgents，具語意推理但受隨機性與數值幻覺影響）。2026 年兩項關鍵實證——Koviazin et al.（ACM ICAIF '26）揭露純 LLM 代理人在 `temperature=1` 下累積報酬標準差高達 **9.0–9.4 個百分點**，以及 FinForesight（2026）揭露 **25/27 組**歷史比較存在資訊洩漏——明確指出單純疊加 LLM 無法保證決策可靠度。

### C. 核心問題陳述與本專題定位（Problem Statement & Innovation）
基於上述脈絡，本研究將 **Hybrid TPA-Agent** 精準定位於 **`P1（Hybrid Architecture）` × `P2（Sequential Modeling）` × `Reliable Agentic AI`** 的交集區（明確區隔於底層最佳化 `P3`、大規模預訓練 `P4` 與影像生成 `P5`），正面解決以下系統工程問題：

> **在高微觀雜訊與極端波動的 `BTC/USDT`、`ETH/USDT`（`5m`/`15m`）短線環境中，如何透過「確定性供需區演算法 ＋ 校準 XGBoost（並預留 Selective SSM 時序對照）＋ 受約束 LLM CoT ＋ 程式化風控引擎」之解耦混合架構，在嚴格時點控制（PIT）與真實交易成本下，穩定產出決策一致率 `> 95%`、數值幻覺 `0%`、延遲 `< 1.5 s` 且具備 `WAIT/NO_TRADE` 拒答紀律的可稽核交易決策？**

---

## 3.2 Related Work（增修納入版：50% AI 技術演進與前沿 ＋ 50% 金融領域實證）

### 1. AI 技術脈絡：從樹模型、序列建模到可靠混合代理人（50% AI Technology）
* **表格型機器學習與加密貨幣預測（`P1` 數值基底）**：Chen & Guestrin（2016）提出之 **XGBoost** 在結構化特徵上具備 $\mathcal{O}(T \times D)$ 低延遲優勢，後續研究（arXiv:2407.11786, 2024）證實其可擬合加密貨幣技術指標之非線性關係；但純表格模型將 K 線視為均勻時間切片，缺乏供需空間區塊座標與假突破情境判讀，且未經校準的分類機率不宜直接代入風險期望值公式。
* **金融序列建模演進：從 Transformer 到 Selective SSM（`P2` 序列主軸）**：Transformer（Vaswani et al., 2017）雖突破 RNN/LSTM 之長程依賴瓶頸，但其 $\mathcal{O}(N^2)$ 自注意力機制在高頻非平穩 `5m`/`15m` K 線中易對微觀盤整雜訊過度分配權重。Dao & Gu（2024）提出之 **Mamba-2（Structured State Space Duality）** 兼具線性複雜度 $\mathcal{O}(N)$、輸入依賴選擇性記憶（保留關鍵轉折、遺忘雜訊）與 2–8× 加速特性，為本專題 Layer 2 進階深度時序對照組提供嚴謹的 2026 前沿技術選擇。
* **MoE、約束解碼與金融 LLM 代理人可靠性危機（`P1` 前沿與評估基準）**：Wei et al.（2022）之 Chain-of-Thought 賦予 LLM 多步推理能力，而 Sparse MoE（Jiang et al., 2024）透過稀疏激活專家網路大幅壓低推論延遲，Willard & Louf（2023）則以有限狀態機（FSM）約束解碼實現 100% JSON Schema 語法合規。然而，現有純 LLM 金融多代理人架構（如 TradingAgents）未將數值運算與語意推理分離，導致 Koviazin et al.（2026）實測出現 **9.0–9.4 個百分點**的跨次報酬變異；同時 FinForesight（2026）證實未實施 **Point-in-Time（PIT）** 隔離會造成嚴重歷史洩漏，加入 PIT 過濾後評估落差可縮減 **76%**。

### 2. 金融領域知識：微觀結構、價格行為學與風控紀律（50% Domain Knowledge）
* **加密貨幣市場微觀結構與摩擦成本**：Almeida & Gonçalves（2023/2024）統整 138 篇研究指出，加密市場高頻雜訊、買賣價差與手續費滑點會迅速侵蝕未計成本之策略報酬，此點直接支撐本專題放棄 `1m` 週期並統一納入 `0.04%` Taker 手續費與滑點。
* **價格行為學與客觀供需結構**：Brooks（2012）系統化定義了 Pinbar 被動吸收、支撐壓力互換（S/R Flip）、流動性掃蕩（Liquidity Sweep）與結構反轉（ChoCh），但既有開源幾何工具（KDE、Pivot Points）僅繪製靜態水平線，無法動態追蹤未回測吸收區間與機率校準。
* **散戶行為實證與強制不交易必要性**：SEBI（2026）針對 786 萬名衍生品交易者揭露之 **87.7%** 虧損率與 **90–92%** 續虧率，證明缺乏硬性停損與拒答門檻是短線交易失靈的結構主因。

### 3. 研究缺口總結（Research Gap）
綜合前述 12 篇文獻，既有研究尚未在**嚴格 PIT 時點隔離**與**真實交易摩擦成本**下，系統性驗證「確定性空間幾何（Layer 2.1）× 校準機率模型／Mamba-2 時序對照（Layer 2.2）× MoE 與約束解碼語意複核（Layer 3）× 程式化強制不交易風控（Layer 4）」之解耦混合架構，能否同時將多輪決策一致率推升至 `> 95%`、根除數值幻覺並改善風險調整後淨績效。

---

## 3.3 Proposed Scheme（增修納入版：四層八模組 ＋ 2026 前沿對接 ＋ HITL 前端架構）

### 1. 四層八模組解耦混合架構與 2026 前沿升級插槽

**Hybrid TPA-Agent** 遵循「**確定性數值先行、機率校準篩選、受約束語意複核、程式化風控鎖底**」四大原則，全管線不含網路等待控制在 **`< 1.5 秒`** 內完成，並保留對接 2026–2027 前沿技術的模組化插槽：

```mermaid
flowchart TB
    subgraph L1["Layer 1: 輸入與時點守門 (Input & PIT Governance)"]
        M11["(1.1) User Preference Block<br/>symbol, 5m/15m, R_tol≤5%, 手續費/滑點"]
        M12["(1.2) Data Ingestion Engine<br/>PIT Guard: bar.close_time ≤ t + 心跳監控"]
        M11 --> M12
    end

    subgraph L2["Layer 2: 核心分析運算層 (Spatial & Probabilistic Engines, < 20ms)"]
        M21["(2.1) Deterministic S&D Zone Engine<br/>O(N) 雙指針極值 + Volume Profile HVN + S/R Flip"]
        M22["(2.2) ML Win-Rate Engine<br/>校準後 XGBoost 條件勝率 W (Brier Score)"]
        M22F["[2026 P2 前沿對照插槽]<br/>Selective SSM / Mamba-2 O(N) 高頻降噪編碼器"]
        M21 --> M22
        M21 -.->|"消融對照"| M22F
    end

    G1{"W ≥ W_min (0.55) ?"}

    subgraph L3["Layer 3: 受約束語意推理層 (Constrained Agentic Reasoning, 800–1200ms)"]
        M31["(3.1) Domain Knowledge Base<br/>Pinbar 吸收 / Liquidity Sweep / ChoCh / S/R Flip"]
        M32["(3.2) Planner & Reasoning Agent<br/>Sparse MoE + temp=0.0 + FSM JSON 約束解碼 (唯讀數值)"]
        M31 --> M32
    end

    subgraph L4["Layer 4: 程式化風控與人機覆核層 (Programmatic Risk & HITL, < 10ms)"]
        M41["(4.1) Decision & Risk Engine<br/>ATR 動態 SL/TP • RR ≥ 2.0 • 含成本 E > 0 • 三級降級"]
        M42["(4.2) HITL Output Interface<br/>首選: Next.js + Lightweight Charts (60fps)<br/>原型: Streamlit + Plotly"]
        M41 --> M42
    end

    WAIT["強制輸出 WAIT / NO_TRADE<br/>(寫入反事實機會成本追蹤日誌)"]

    M12 --> M21
    M22 --> G1
    G1 -- "No (短路淘汰)" --> WAIT
    G1 -- "Yes" --> M32
    M32 --> M41
    M41 -- "風控未過 / 異常降級" --> WAIT
```

### 2. 核心演算法分工與風控數學約束
* **Layer 1（PIT 隔離守門）**：強制檢核 `bar.close_time <= t`，排除任何未來 K 線與無時間戳資訊，徹底對接 FinForesight（2026）防洩漏標準。
* **Layer 2（空間結構 ＋ 機率校準 ＋ `P2` Mamba-2 擴充插槽）**：Module 2.1 以確定性演算法標記未回測供需區（`UNMITIGATED`）與 `S/R Flip` 狀態；Module 2.2 採用經 Platt/Isotonic 校準之 XGBoost 輸出條件勝率 $W$，於 $W < W_{\min}$ 時即刻短路輸出 `WAIT/NO_TRADE`（`< 20 ms`）。同時於實驗中以 **Selective SSM（Mamba-2）** 作為 `P2` 進階時序特徵編碼器對照組，實證檢驗深度序列降噪是否能超越「確定性供需區 ＋ XGBoost」。
* **Layer 3（`P1` MoE ＋ 約束解碼語意複核）**：Module 3.2 採用輕量 **Sparse MoE** 模型，強制鎖定 `temperature = 0.0` 並導入 **FSM JSON Schema 約束解碼（Constrained Decoding）**，僅針對唯讀 JSON 盤面特徵與 Module 3.1 價格行為規則庫執行結構證據審查，**嚴禁 LLM 計算或改寫任何價格、停損或倉位浮點數**。
* **Layer 4（程式化風控與 HITL 前端介面）**：Module 4.1 以確定性 Python 引擎計算動態 ATR 停損、反方向供需區停利、風報比 $RR = \frac{P_{\text{tp}} - P_{\text{entry}}}{P_{\text{entry}} - P_{\text{sl}}} \ge 2.0$、含交易成本之數學期望值 $E = (W \times RR) - ((1 - W) \times 1.0) > 0$ 及部位規模 $\text{Pos} = \frac{\text{Equity} \times R_{\text{tol}}}{|P_{\text{entry}} - P_{\text{sl}}|}$；任一條件未過或遭遇心跳延遲／API 逾時，即依三級降級協定強制輸出 `WAIT/NO_TRADE` 並記錄反事實後續價格。

### 3. Module 4.2 人工覆核前端架構選型（HITL Terminal）
為滿足人機協同在 **1.5 秒延遲預算**內的即時判讀需求，Module 4.2 規劃雙軌前端部署策略：
1. **首選正式版（Next.js + TypeScript + TradingView Lightweight Charts + Tailwind CSS）**：透過 Canvas 60fps 渲染 K 線與成交量，疊加「未回測供需區色塊」與「Entry / SL / TP 水平標線」，並以 WebSocket/SSE 同步串流即時報價、XGBoost 校準勝率與 LLM CoT 結構證據鏈，完整記錄交易員的核准／拒單稽核日誌。
2. **快速原型版（Streamlit + `streamlit-lightweight-charts` / Plotly）**：與 Python 後端無縫整合，內建 $W_{\min}$、$RR_{\min}$、$k_{\text{ATR}}$ 敏感度參數滑桿與消融實驗對照儀表板，適用於 1–2 週課堂專題快速交付與現場互動展示。

---

# 第四章、DIC6 資訊圖表（Infographic — 老師規定）

為滿足課程對資訊圖表兼具**視覺傳達力**與**學術文字精準度**之雙重標準，本報告同步交付三份資訊圖表資源：

1. **主圖｜高解析 2x Retina 零錯字資訊圖表（PNG）**：[`docs/DIC6_Infographic.png`](./DIC6_Infographic.png) — 100% 繁體中文零錯字、零裁切，涵蓋 `P1–P5` 路徑圖、2026 前沿三大箭頭、四層八模組架構、`T1–T5` 總覽與前端選型，可直接插入簡報（PPT）與 Word/PDF 報告。
2. **向量可編輯／列印原檔（HTML/SVG）**：[`docs/DIC6_Infographic.html`](./DIC6_Infographic.html) — 以瀏覽器開啟即可全螢幕展示或透過 `Ctrl + P` 一鍵匯出無失真 PDF，後續微調文字或數據皆極為方便。
3. **視覺海報備選版（AI 繪製 JPG）**：[`docs/DIC6_Infographic_AI.jpg`](./DIC6_Infographic_AI.jpg) — 偏視覺插畫風格的海報備選方案（註：AI 生圖偶有極小字元筆畫誤差，正式繳交建議以第 1 項 `DIC6_Infographic.png` 為主）。

<div align="center">
  <img src="./DIC6_Infographic.png" alt="DIC6 Hybrid TPA-Agent 深度學習技術定位與 2026 前沿藍圖資訊圖表" width="100%" />
  <p><em>圖 4-1：DIC6 資訊圖表 — 深度學習五大路徑定位（P1 × P2）、2026 前沿三大突破、四層八模組解耦架構與 Module 4.2 HITL 前端選型</em></p>
</div>

---

# 第五章、AI 協作對話脈絡摘要（Deliverable 1：對話繳交附件）

> 本節彙整本次 DIC6 人機協作討論之關鍵收斂歷程，建議同學繳交時附上「本頁摘要 ＋ 實際對話匯出／截圖」以完整符合「繳交 1：對話」規定。

1. **Step 1｜專案環境對接與現況盤點**：將遠端 GitHub 專案庫（`IOT-DIC4.git`）同步至本地工作區，核對既有 [`DESIGN.md`](../DESIGN.md)、[`docs/introduction.md`](./introduction.md)、[`docs/related-work.md`](./related-work.md) 與 [`docs/references.md`](./references.md) 之四層八模組架構與已核實文獻基線。
2. **Step 2｜AI 成功路徑定位（DIC6 任務 1）**：將 Hybrid TPA-Agent 映射至 1986–2027 深度學習五大路徑（`P1–P5`），確認核心圓內座標為 **`P1（Hybrid Architecture）` × `P2（Sequential Modeling）` × `Reliable Agentic AI`**，並明確闡述不屬 `P3`/`P4`/`P5` 之邊界理由與指向 2026 前沿的三條延伸箭頭。
3. **Step 3｜潛在技術與真實文獻查核（DIC6 任務 2）**：針對 2026 前沿關鍵技術查核原始論文出處——**Mamba-2**（Dao & Gu, ICML 2024）、**Sparse MoE**（Jiang et al., Mixtral 2024）與 **FSM Constrained Decoding**（Willard & Louf, Outlines 2023），整合既有 7 篇核心金融與 AI 文獻構成 **12 篇核實 Article Summary Table**，並提出 Module 4.2 人工覆核前端兩階段選型方案（Next.js + Lightweight Charts vs. Streamlit）。
4. **Step 4｜論文章節改寫與資訊圖表產製**：將 DIC6 成果直接轉化為可併入期末專題的 **Introduction / Related Work / Proposed Scheme** 增修稿，並產製老師規定之雙版本高解析資訊圖表（PNG 視覺海報 ＋ HTML/SVG 零錯字列印版）。

---

# 第六章、參考文獻（Verified References）

1. **Chen, T., & Guestrin, C.** (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (KDD '16)*, pp. 785–794.
2. **arXiv:2407.11786.** (2024). Cryptocurrency Price Forecasting Using XGBoost Regressor and Technical Indicators. *arXiv preprint*. DOI: `10.48550/arXiv.2407.11786`.
3. **Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I.** (2017). Attention Is All You Need. *Advances in Neural Information Processing Systems (NeurIPS '17)*, 30.
4. **Dao, T., & Gu, A.** (2024). Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality. *Proceedings of the 41st International Conference on Machine Learning (ICML '24)* / `arXiv:2405.21060`.
5. **Jiang, A. Q., Sablayrolles, A., Roux, A., Mensch, A., et al.** (2024). Mixtral of Experts. *arXiv preprint* `arXiv:2401.04088`.
6. **Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q., & Zhou, D.** (2022). Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. *Advances in Neural Information Processing Systems (NeurIPS '22)*, 35.
7. **Willard, B. T., & Louf, R.** (2023). Efficient Guided Generation for Large Language Models. *arXiv preprint* `arXiv:2307.09702`.
8. **Koviazin, A., Mudarisov, T., Polyachenko, E., & State, R.** (2026). Reproducibility in the TradingAgents Framework. *Proceedings of the 2026 International Conference on Artificial Intelligence and Fintech (ICAIF '26)*, ACM, pp. 365–370. DOI: `10.1145/3800973.3801029`.
9. **FinForesight Authors.** (2026). FinForesight: Assessing Information Leakage and LLM Financial Prediction Capabilities. *arXiv preprint*.
10. **Almeida, J., & Gonçalves, T. C.** (2023/2024). Cryptocurrency market microstructure: a systematic literature review. *Annals of Operations Research*. DOI: `10.1007/s10479-023-05627-5`.
11. **Brooks, A.** (2012). *Reading Price Charts Bar by Bar: The Technical Analysis of Price Action for the Serious Trader*. John Wiley & Sons.
12. **Securities and Exchange Board of India (SEBI), Department of Economic and Policy Analysis (DEPA).** (2026, August). *Trading Behaviour of Individual Traders in the Equity Derivatives Segment (FY25–FY26)*. Official Regulatory Study, SEBI.
13. **Reuters.** (2025, October). *Crypto markets face severe liquidation event amid volatile trading conditions*（兩日內逾 190 億美元槓桿強制平倉與 BTC 逾 14% 跌幅報導）.
