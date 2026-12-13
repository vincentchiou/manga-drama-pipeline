# OneStack 漫劇工坊（`manga-drama-pipeline`）

專為本機 GPU（如 RTX 5060 Ti）與雲端混合環境打造的 **AI 漫劇／好萊塢短劇自動化工作流技能**。

## 核心特色
1. **五道人工確認閘門（Human-in-the-Loop）**：Gate 1 劇本 ➔ Gate 2 四大資產 ➔ Gate 3 分鏡預演 ➔ Gate 4 SOTA 語音試聽 ➔ Gate 5 合成驗收，每步動手前必先討論計畫與材料。
2. **四大視覺資產全鎖定**：角色設定圖、場景空景基準圖、關鍵道具圖、畫風色調錨點，徹底防變臉與場景漂移。
3. **好萊塢防扭曲拆鏡鐵律**：複雜奔跑動作拆為「特寫動作 ➔ 腳部踩水花 ➔ 背影衝刺」，並以原生 20-step `MiniMax H3` 生成電影級動態。
4. **台灣國語 SOTA 語音與複製**：優先支援本機 `BreezyVoice-300M`、`F5-TTS`、`IndexTTS2`（8 維情感向量）、`Fish Speech`，嚴禁未經同意降級 `edge-tts`。
5. **智能對嘴模組**：Gate 3 自動判斷 `lip_sync`，Gate 5 分流 `LatentSync 1.6`（`25fps + 16kHz`）與 `Wan2.1 InfiniteTalk`（必掛 `wav2vec2-chinese-base_fp16`）。
6. **斷點接手與「初始化」一鍵體檢**：透過 `STATE.md` 與 `logs/WORKLOG.md` 實現跨電腦、跨對話零失真接手。
