# DIC6 第四部分：MIT 網課與頂尖大學 MOOCs 互動教案、視覺學習地圖與實作落地

> **專題名稱**：**Hybrid TPA-Agent**（Hybrid Technical & Price Action Agent）  
> **中文題目**：結合確定性供需區、機器學習與大型語言模型之可靠短線交易輔助系統  
> **專題組員**：7115056027 陳柏安、7114056115 侯佳旻、7114068023 陳威碩、7114068027 陳沐德、7115068026 古富綿  
> **對應白板要求**：**Part 4 — MIT 網課（配合 ChatGPT 教案）互動**（含多張視覺化學習地圖與架構圖輔助）  
> **專案 GitHub**：`https://github.com/naz0914/IOT-DIC4.git`

---

## 一、 課堂示範方法論（Flow Matching `P5`）與本專題雙軌對照

老師於課堂上示範的 DIC6 學習 SOP，核心邏輯為：**「先定位前沿技術 → 歸類至十大 Success Path → 鎖定 MIT／頂尖名校 MOOCs 公開課與原作者手冊 → 進行互動式教案學習與專題落地」**。

### 1.1 老師示範案例解析：Flow Matching（流匹配）歸屬 `P5` 生成式學習
* **演進主軸**：`VAE (2013)` → `GAN (2014)` → `Normalizing Flow (2015)` → `DDPM (2020)` → `Flow Matching (2022–2023)` → **2026–2027 前沿：One-Step Generation（單步生成）、Flow-GRPO、dLLM（Diffusion LLM）**。
* **為何屬於 `P5`**：本質為從簡單先驗（高斯雜訊）生成複雜目標資料分布；透過直接回歸連續時間向量場（Velocity Field / ODE 傳輸路徑）拉直生成軌跡，解決傳統擴散模型數十至上百步取樣過慢之痛點。
* **對應 MIT 官方課程與學習順序**：
  1. 首選課程：**MIT 6.S184: Introduction to Flow Matching and Diffusion Models (2025 IAP / 2026 最新版)**（Peter Holderrieth, Ezra Erives；[YouTube Lecture 01](https://www.youtube.com/watch?v=9eJQQVrUUoI)）。
  2. 原作者講座：**Yaron Lipman**（Meta AI）《*Flow Matching: Simplifying and Generalizing Diffusion Models*》。
  3. 官方實作手冊：Meta AI《*Flow Matching Guide and Code*》（`arXiv:2412.06264`）。
* **與 Hybrid TPA-Agent 之區隔與未來交集（課堂 QA 備用）**：本專題主軸明確落於 **`P1`（Hybrid Architecture）** 與 **`P2`（Sequential Modeling）**，不屬於 `P5`；然若未來針對極端行情（如 2025 年 10 月 190 億美元清算事件）進行壓力測試時遇到真實黑天鵝樣本稀缺，可借鏡 `P5` Flow Matching 生成**「合成極端 K 線路徑（Synthetic Stress Scenarios）」**擴充風控壓力測試集。

### 1.2 將老師 SOP 完整套用至 Hybrid TPA-Agent（三軌 MOOCs 精選地圖）

| 專題核心技術 | 所屬 Success Path | 對應 Hybrid TPA-Agent 模組 | 精選 MIT / Stanford / Berkeley 公開課 | 解決之核心研究痛點 |
| :--- | :---: | :--- | :--- | :--- |
| **Hybrid Architecture / MoE** | `P1` (`S1`) | 全系統四層解耦、Layer 3 延遲控制 | **Stanford CS336 (Spring 2025) Lec 4**: [Mixture of Experts](https://www.youtube.com/watch?v=LPv1KfUXLCo) | 以異質分工與稀疏路由壓低推論延遲（全管線 `< 1.5s`）並維持高一致性 |
| **Transformer → Selective SSM / Mamba** | `P2` (`S2`) | Layer 2 高頻 `5m/15m` 時序編碼對照組 | **MIT 6.S191 (2026) Lec 2**: [RNNs, Transformers, and Attention](https://www.youtube.com/watch?v=d02VkQ9MP44) ＋ [Yannic Kilcher Mamba 精講](https://www.youtube.com/watch?v=9dSkvxS2EB0) ＋ [Albert Gu 作者專訪](https://www.youtube.com/watch?v=1zjMalKLHiA) | 理解 Transformer $O(N^2)$ 瓶頸，以及 Selective SSM 如何以線性 $O(N)$ 動態過濾高頻金融雜訊 |
| **Reliable LLM Agents（Compound AI）** | `Agentic AI` (`S6`/`S8`) | Layer 3 CoT 約束解碼、Layer 4 `WAIT` 拒答與評估 | **UC Berkeley CS294-196 (Fall 2025)**: [LLM Agents Overview](https://www.youtube.com/watch?v=r1qZpYAmqmg) | 正面回應 ACM 2026 隨機性變異（9.0–9.4pp）與 FinForesight 洩漏，落實可重現評估 |

![DIC6 Part 4 圖 1：老師示範 SOP 與 Hybrid TPA-Agent 雙軌對照](./DIC6_Part4_Fig1_SOP_Map.png)

---

## 二、 MIT 6.S191 (2026) Lecture 2 完整六章節互動學習地圖（`P2` 核心精讀）

比照老師示範（貼上 MIT 公開課連結並下達 `let's study` 產出彩色學習地圖），以下將 **MIT 6.S191 (2026 Edition) Lecture 2: *Recurrent Neural Networks, Transformers, and Attention***（講師 Ava Amini，[課程影片](https://www.youtube.com/watch?v=d02VkQ9MP44)）拆分為 **`01–06` 六大章節**，並逐章精讀對接至 Hybrid TPA-Agent：

![DIC6 Part 4 圖 2：MIT 6.S191 (2026) 完整六章節彩色學習地圖](./DIC6_Part4_Learning_Map.png)

### 2.1 六章節核心觀念與 Hybrid TPA-Agent 深度對映

| 編號 | 課程章節 | 核心數學與架構觀念 | 在 Hybrid TPA-Agent 中的實際定位 | 互動教案檢核重點（Self-Check QA） |
| :---: | :--- | :--- | :--- | :--- |
| **`01`** | **Sequence Modeling Fundamentals** | 時間相依性 → 歷史狀態記憶 → 預測條件分布 $p(y_t \mid x_{1:t})$ | 對應 `BTC/USDT`、`ETH/USDT` `5m/15m` 非平穩 OHLCV 序列與 PIT 時點條件分布 $p(y_t \mid x_t, Z_t, \mathcal{D}_{\le t})$ | 為何金融時序不能像影像做隨機 K-fold 打散？（會破壞因果並導致未來洩漏） |
| **`02`** | **RNNs & BPTT** | 遞迴狀態 $h_t = \tanh(W_{hh}h_{t-1} + W_{xh}x_t)$ → 隨時間反向傳播（BPTT）與梯度消失 | 解釋早期純遞迴金融模型為何記不住 200–500 根 K 線前形成的關鍵供需起漲點 | 梯度消失如何讓 RNN 遺忘早期機構訂單區？ |
| **`03`** | **Gated Architectures (LSTM & GRU)** | 記憶細胞（Cell State）＋ 遺忘／輸入／輸出閘門，緩解長程遺忘 | 對應 `P2` 中期演進；說明純序列網路仍缺乏顯式價格空間座標與交易成本意識 | LSTM 雖緩解梯度消失，為何仍無法像 Transformer 平行訓練？ |
| **`04`** | **Limitations of Recurrence & Attention** | 序列瓶頸（無法平行）＋ 單一向量資訊壓縮 → 動態注意力權重聚焦關鍵時間點 | 引出為何應聚焦「關鍵轉折 K 線（Swing High/Low、Pinbar、Sweep）」而非平均看待所有盤整雜訊 | Attention 如何直接跨越數百步抓取特定歷史 K 線訊號？ |
| **`05`** | **Self-Attention & Transformer** | $Q/K/V$ 矩陣、$\text{softmax}(QK^\top/\sqrt{d_k})V$、Multi-Head Attention 與位置編碼 | 構成 **Layer 3（LLM CoT 代理人）** 底層原理，解釋為何 LLM 擅長語意脈絡關聯卻不適合執行精確浮點數停損計算 | 為何不讓 Transformer/LLM 直接讀取 500 根原始 K 線算停損價？ |
| **`06`** | **Complexity Bottleneck & 2026 Frontiers** | $O(N^2)$ 二次方計算瓶頸與高頻雜訊過擬合 → 演進至 **Selective SSM / Mamba-2 ($O(N)$)** | 直接支撐 Layer 2 現行「確定性供需區 ($O(N)$) ＋ XGBoost (`< 20ms`)」設計，並預留 **Mamba-2** 作為高頻降噪對照插槽 | Selective SSM 的輸入依賴閘控（$\Delta_t, B_t, C_t$）為何比全連接注意力更抗盤整雜訊？ |

![DIC6 Part 4 圖 3：從 RNN、Transformer 到 Selective SSM / Mamba-2 序列架構演進視覺對照](./DIC6_Part4_Fig3_Seq_Evolution.png)

---

## 三、 UC Berkeley CS294-196 (Agentic AI MOOC) 專題落地精華與三頁簡報講稿

在三門頂尖公開課中，對本學期專題投資報酬率最高的是 **UC Berkeley CS294-196（Agentic AI MOOC）**。其核心概念 **Compound AI Systems（複合式 AI 系統）**、**Constrained Tool Use（受約束工具調用）** 與 **Agent Evaluation（代理人評估框架）**，可直接強化本專題第 4 章架構與第 5 章實驗設計。

![DIC6 Part 4 圖 4：Compound AI System 三道可靠性護欄架構圖](./DIC6_Part4_Fig4_Compound_Guardrails.png)

### 3.1 可直接放進專題簡報的三頁核心結構（Slide 1–3）

* **Slide 1｜理論定位：從單一 LLM 轉向 Compound AI System（對應 `P1`）**
  * **痛點**：純 LLM 代理人（如 TradingAgents）於 $T=1$ 下三個月累積報酬標準差達 `9.0–9.4 pp`，且易產生數值幻覺。
  * **借鏡**：Berkeley Compound AI System 強調可靠性來自將任務解耦為「確定性工具（Tools）」與「語意推理器（Planner）」。
  * **落點**：將 Hybrid TPA-Agent 定義為 `P1 (Hybrid Architecture)` 在金融短線交易之可否證分工假說。
* **Slide 2｜架構落地：受約束工具調用與三道可靠性護欄（對應第 4 章）**
  * **護欄 1（Deterministic Tool Grounding）**：供需區（`< 15 ms`）與校準 XGBoost（`< 5 ms`）封裝為唯讀 JSON 工具，嚴禁 LLM 自行估算價位或倉位。
  * **護欄 2（Constrained Decoding）**：Layer 3 鎖定 `Temperature = 0` ＋ Pydantic JSON Schema，強制輸出 `is_valid_setup`、`pattern_detected` 與 `evidence`，延遲鎖在 `800–1200 ms`（全管線 `< 1.5 s`）。
  * **護欄 3（Abstention & HITL Guardrail）**：Layer 4 以含 0.04% 手續費之淨期望值 $E^{\text{net}} > 0$ 與 `WAIT/NO_TRADE` 把關，並保留人工最終覆核權。
* **Slide 3｜評估升級：導入 Agentic Evaluation 框架（對應第 5 章）**
  * **超越單次績效**：同步檢驗 **決策軌跡合規性**、**跨次一致率（CR > 95%）**、**數值錯誤率（0%）** 與 **工程代價（Latency & API Cost）**。
  * **四階段驗證與拒答量化**：時間切分 → PIT 時點控制（FinForesight）→ 2025-10 190 億美元清算壓測 → 前瞻模擬，並追蹤所有 `WAIT` 訊號反事實結果（LAR / NAV）。

### 3.2 Agentic 可靠度消融對照表（直接放第 5 章與簡報實驗頁）

| 實驗組別 | 工具與數值邊界 (Tool Grounding) | 輸出約束與風控 (Guardrail) | 對應檢驗問題 | 重點觀測指標（除淨報酬 / MDD 外） |
| :--- | :--- | :--- | :---: | :--- |
| **Baseline 3：純 LLM 代理人** | 無（直接讀取 OHLCV 文本估算點位） | 自由生成 Prompt，無強制程式風控 | 純生成基準 | 跨次一致率（預期 `< 60%`）、數值錯誤率、風控違規率 |
| **Ablation：供需區 + XGBoost** | 有（確定性空間 ＋ 表格機率模型） | 程式化 $W$、$RR$ 雙門檻（無 LLM 過濾） | `RQ1 / RQ2` | 交易保留率、假突破過濾比例、Brier Score & ECE 校準 |
| **本專題：Hybrid TPA-Agent** | 有（數值與空間 100% 確定性工具） | `Temp=0` ＋ JSON Schema 約束解碼 ＋ 程式風控 ＋ `WAIT` | `RQ3 / RQ4 / RQ5` | 跨次一致率（目標 `> 95%`）、反事實 LAR/NAV、延遲 `< 1.5s` 與 API 費用 |

![DIC6 Part 4 圖 5：MOOC 三階段落地路線圖與 Agentic 消融指標對照](./DIC6_Part4_Fig5_Roadmap_Ablation.png)

### 3.3 論文／簡報標準學術論述段落

> 「借鏡 UC Berkeley Agentic AI 課程提出的複合式 AI 系統（Compound AI System）與代理人評估原則，本研究將 Hybrid TPA-Agent 明確界定為**確定性工具與受約束語意推理之分工架構**。不同於純 LLM 代理人直接承擔數值估算而衍生高度生成變異，本系統將空間定位、條件機率與動態風控鎖定於確定性程式工具中，並透過低溫度設定與 JSON Schema 約束解碼收斂語言模型的輸出空間。在實驗驗證上，本研究不僅比較扣除成本後的淨報酬與最大回撤，更同步量測跨次執行一致率、數值錯誤率、風控違規率以及 `WAIT/NO_TRADE` 拒答機制的機會成本，藉此在嚴格的時點控制（Point-in-Time）與極端行情壓力測試下，實證界定大型語言模型於短線交易中的實際增益與適用邊界。」

### 3.4 三頁簡報完整口頭報告講稿（約 3–4 分鐘）

* **Slide 1 講稿（理論定位）**：  
  「各位老師、同學大家好。在梳理完深度學習十大成功路徑後，我們將 Hybrid TPA-Agent 明確定位在 `P1（Hybrid Architecture）` 與 `P2（Sequential Modeling）` 的交集，並進一步導入 UC Berkeley Agentic AI 課程的核心觀念——Compound AI System（複合式 AI 系統）。為什麼我們不直接用單一大型語言模型來做交易？根據 2026 年 ACM 針對 TradingAgents 的重現性研究，純 LLM 代理人在溫度 1 的設定下，三個月報酬標準差高達 9 個百分點以上，代表同樣一份行情跑兩次，結果可能完全不同。因此我們的核心假說很單純：系統的可靠度不是靠把單一模型做大，而是把『確定性數值運算』與『語意推理』徹底解耦分工。」
* **Slide 2 講稿（架構落地）**：  
  「具體在第四章的系統設計上，我們建立了三道可靠性護欄：第一道是確定性工具錨定。供需區定位與 XGBoost 勝率估計全部封裝為確定性 Python 工具，合計耗時不到 20 毫秒，直接吐出結構化 JSON，嚴禁 LLM 自己去猜停損點或算風報比。第二道是結構化約束解碼。Layer 3 的 LLM 設定為低溫度（Temperature = 0）並綁定 JSON Schema，強制它只能根據價格行為知識庫輸出可稽核的證據鏈，同時把全管線延遲控制在 1.5 秒以內。第三道是程式化風控與拒答護欄。只要勝率或風報比未達門檻，系統就會強制輸出 `WAIT/NO_TRADE`，並保留人類交易員最後覆核的權限。」
* **Slide 3 講稿（評估升級）**：  
  「最後在第五章的實驗設計上，我們借鏡了 Agentic AI 的評估原則與 2026 年 FinForesight 的資訊洩漏研究。我們不把單次回測報酬當成唯一指標，而是設計了四階段驗證：包含嚴格時間切分、Point-in-Time 時點控制、以 2025 年 10 月 190 億美元加密貨幣清算事件作為極端行情壓力測試，以及前瞻模擬交易。在指標上，除了淨報酬與最大回撤，我們特別加入了跨次執行一致率、風控違規率，以及追蹤所有被系統拒絕的 `WAIT` 訊號後續走勢，去量化『避開虧損』與『錯失機會』的真實權衡。透過這套消融實驗，我們希望客觀驗證 LLM 在短線交易中的真實增益與適用邊界。」

---

## 四、 Layer 3 原型實作：JSON Schema 約束解碼與確定性工具介面（Python）

完整可執行原型程式已保存於 [`docs/dic6_part4_layer3_demo.py`](./dic6_part4_layer3_demo.py)，嚴格實作 Pydantic `PriceActionReasoning` 約束解碼 Schema、確定性工具輸出介面與含 0.04% Taker 手續費及滑點之程式化風控引擎（`programmatic_risk_engine`）：

```json
// 實際端到端測試輸出（BTC/USDT 15m，PIT 時間戳鎖定）
{
  "status": "APPROVED",
  "pit_timestamp": "2026-12-09T10:15:00Z",
  "entry": 63950.0,
  "stop_loss": 63750.0,
  "take_profit": 65200.0,
  "rr": 6.25,
  "expectancy_nom_R": 3.5,
  "friction_cost_R": 0.32,
  "expectancy_net_R": 3.18,
  "max_account_risk": "1.0%",
  "pattern": "Liquidity_Sweep",
  "evidence": [
    "價格回測未測試需求區上緣 ($63,800-$64,000) 並強勢收回",
    "Volume Z-score 達 +2.3 且收長下影線，顯示被動吸收"
  ]
}
```

---

## 五、 參考公開課與核心文獻快速索引

1. **UC Berkeley CS294-196 (Fall 2025)** — *Agentic AI MOOC: LLM Agents Overview*（[YouTube](https://www.youtube.com/watch?v=r1qZpYAmqmg)）
2. **Stanford CS336 (Spring 2025)** — *Lecture 4: Mixture of Experts*（[YouTube](https://www.youtube.com/watch?v=LPv1KfUXLCo)）
3. **MIT 6.S191 (2026 Edition)** — *Lecture 2: Recurrent Neural Networks, Transformers, and Attention*（[YouTube](https://www.youtube.com/watch?v=d02VkQ9MP44)）
4. **Mamba / Selective SSM 補充精講** — Yannic Kilcher 論文精講（[YouTube](https://www.youtube.com/watch?v=9dSkvxS2EB0)）｜ Albert Gu 原作者專訪（[YouTube](https://www.youtube.com/watch?v=1zjMalKLHiA)）
5. **MIT 6.S184 (2025/2026，課堂示範 `P5` 對照)** — *Introduction to Flow Matching and Diffusion Models*（[YouTube](https://www.youtube.com/watch?v=9eJQQVrUUoI)）｜ Meta AI《*Flow Matching Guide and Code*》（`arXiv:2412.06264`）
6. **核心佐證文獻**：SEBI (2026, 87.7% 虧損)、Reuters (2025.10.13, 190 億美元強制清算)、Koviazin et al. (ACM ICAIF '26, 9.0–9.4pp 標準差)、FinForesight (2026.11, PIT 縮減 76% 落差)。
