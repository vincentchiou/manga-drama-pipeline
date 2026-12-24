# Changelog — `manga-drama-pipeline`

## [1.3.1] - 2026-12-24
- 新增確定性閘門考卷 `scripts/verify_gate.py`：於 Gate 4/5 前自動檢查 `shotlist.json` 鏡頭數上限、`lip_sync` 欄位與配音長度是否預留 `>= 0.5s` 呼吸空間。

## [1.3.0] - 2026-12-13
### Added & Improved
- **好萊塢拆鏡防扭曲鐵律（Gate 3）**：明訂 30 秒短片上限 4～5 鏡，禁止單圖硬跑 5～8 秒全身側拍跑步，改採「特寫動作 ➔ 低角度腳部 ➔ 背影衝刺」並優先使用原生 20-step `MiniMax H3`。
- **繁中智能對嘴模組（Gate 3 & Gate 5）**：自動依劇情判斷 `lip_sync`，分流 `LatentSync 1.6`（`25fps`＋`16kHz`）與 `Wan2.1 InfiniteTalk`（必掛 `wav2vec2-chinese-base_fp16.safetensors`）。
- **本機 `BreezyVoice-300M` 實戰避坑規範（Gate 4）**：記錄 `HF_HUB_DISABLE_XET=1`、`soundfile` 讀寫修補、禁用部分手動注音標記防吞字，以及 `F5-TTS` 參考音 ≤ 12 秒鐵律。
- **混音與防閃退成片鐵律（Gate 5）**：統一 `48kHz stereo`、`asplit=2` 防人聲遺失、純英文暫存目錄避開 `libass` 閃退，以及片尾標題深色外框高對比規範。

## [1.2.0] - 2026-12-07
- 加入「初始化」一鍵換機環境體檢指令，以及 Gate 2 / Gate 4 / Gate 5 主動詢問 `/swarm` 加速模式機制。

## [1.0.0] - 2026-12-07
- 初版發佈：五道閘門工作流、四大資產鎖定、斷點接手 `STATE.md` 與 `WORKLOG.md`。
