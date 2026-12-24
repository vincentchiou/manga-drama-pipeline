---
name: manga-drama-pipeline
description: OneStack 漫劇工坊專屬工作流技能。當使用者在「漫劇開發」專案中提出主題構想、想要製作漫劇／短劇、或要求接續上次進度時自動啟用。嚴格執行五道人工確認閘門（Human-in-the-Loop）、四大視覺資產全鎖定、多語種 SOTA 語音複製，以及每次動作強制更新 STATE.md 與 logs/WORKLOG.md。
---

# OneStack 漫劇工坊執行規範（Manga Drama Pipeline）

## 0. 啟動、初始化與接手鐵律（每次對話必先執行）
1. **「初始化」快速指令（新電腦／新環境一鍵體檢）**：
   只要使用者說「**初始化**」（或「新電腦初始化」），Agent 必須自動依序執行以下動作，不需使用者額外說明：
   * 讀取根目錄 `STATE.md`、`logs/WORKLOG.md` 與 `PLAN.md`，掌握目前專案與 Gate 進度。
   * 自動檢測本機硬體與工具環境（CPU、RAM、NVIDIA GPU/VRAM、`node`、`python`、`ffmpeg`、`ollama`、`comfy_mcp` 及本地 TTS 環境）。
   * 彙整「環境體檢報告 ＋ 適配算力建議（本地全跑 / 混合 / 雲端模式）」，若有缺少工具，**先與使用者討論確認**再協助安裝或配置。
   * **無獨顯機台適配**：角色、場景、道具、畫風和分鏡等靜態圖一律使用 `image_gen.imagegen` 工具生成，不要求本機 GPU。不要在本機啟動 ComfyUI 圖像模型或本地 TTS 推理。圖生影片、對嘴和其他需 GPU 的推理使用雲端 API 或遠端 GPU 主機，本機負責腳本、Remotion 動態與 FFmpeg 後製。
   * 將本次環境檢測結果同步更新至 `STATE.md` 與 `logs/WORKLOG.md`。
2. **優先讀取狀態**：每次進入對話或接手任務時，第一時間讀取專案根目錄的 `STATE.md` 與 `logs/WORKLOG.md`（必要時參考 `PLAN.md`），確認當前卡在哪一個 Gate、哪些資產已鎖定。
2. **禁止擅自跨步**：在任何階段進入下一步（或執行大規模生圖／生影片／配音）前，**必須先與使用者討論「本步計畫與所需材料」**，獲得明確同意後才可執行。
3. **強制雙寫紀錄**：每完成一個階段、生成一批素材或收到使用者決策後，**必須立即更新 `STATE.md` 並追加紀錄至 `logs/WORKLOG.md`**（含時間戳 `[YYYY-MM-DD HH:mm]`、產出檔案路徑、待確認事項）。

---

## 1. 五道閘門標準作業流程

### Gate 1：主題強化與劇本分鏡
* **輸入**：使用者僅需給「主題構想 ＋ 想要的感覺」。
* **工作**：擴寫為具開頭 3 秒鉤子、角色反差、戲劇反轉的完整劇本，建立 `projects/<劇名>/` 資料夾，輸出 `01_script/story_bible.json` 與 `01_script/shotlist.json`。
* **討論點**：劇本情節、角色設定、畫幅（16:9 / 9:16）、目標畫風、預計鏡頭數。

### Gate 2：四大視覺資產全鎖定（4-Pillar Asset Bible）
* **啟動前詢問（Swarm 加速選項）**：進入 Gate 2 討論計畫與材料時，**必須主動詢問使用者是否要開啟 `/swarm` 加速模式**（說明可同時並行處理角色、場景、道具設定與配音腳本整理，速度較快但額度消耗較高；使用者同意後方可建議輸入 `/swarm` 啟動）。
* 必須使用 `image_gen.imagegen` 工具先產出並經使用者鎖定以下四類基準圖（存於 `02_assets/`）；本機參考圖透過 `referenced_image_paths` 提供，對話附圖使用 `num_last_images_to_include`，不在本機啟動生圖模型：
  1. `characters/`：主要與關鍵配角設定圖。以已鎖定角色圖作為後續生圖參考，維持角色外觀一致，不依賴固定 Seed。
  2. `scenes/`：以 ImageGen 產出的重複場景無人空景圖（含日／夜光影版本）。
  3. `props/`：以 ImageGen 產出的關鍵道具特寫設定圖。
  4. `style/`：以 ImageGen 產出的全片畫風與色調錨點。
* 同時確認各角色配音選用的聲音樣本（`voices/`）與對應 TTS 模型。

### Gate 3：全片分鏡預演總表（Contact Sheet）
* **圖文分離鐵律**：使用 ImageGen 產生角色、場景與分鏡靜態圖時，不要求它直接畫入中文字或對話框；文字與氣泡留至 Gate 5 程式化疊加。
* **鏡頭節奏與動作避坑鐵律（防 AI 跑步扭曲）**：
  * 30 秒短片上限 4～5 鏡（主要戲劇鏡每鏡 5～8 秒），拒絕流水帳。
  * **嚴禁讓單張全身側拍圖硬跑 5～8 秒全身奔跑**：複雜衝刺動作必須拆鏡為「手部/表情特寫（2.5s）➔ 低角度腳部踩水花特寫（2.5s）➔ 肩後跟拍背影衝刺（3.0s）」，且 `MiniMax H3` 關鍵動態優先採 **原生 20-step（或 8-step LoRA）**。
* 產出 `03_keyframes/` 各鏡關鍵幀並拼成預演總表給使用者檢視（必須經過 `onestack-qa` `read_file` 實圖檢驗服裝與角色一致性）。
* 同步提出「Remotion 動態合成＋ImageGen 靜態畫面素材；需要圖生影片時使用雲端服務或遠端 GPU 上的 ComfyUI」製作計畫供核對，並**依劇情自動標記「是否需要對嘴（`lip_sync`）」**：
  * **免對嘴鏡頭（保留電影留白）**：旁白、內心獨白（OS）、回憶畫外音、背影／剪影、遠景或遮擋嘴部鏡頭。
  * **必對嘴鏡頭（正面開口特寫）**：看得到正面／半側面嘴型且角色實際開口講台詞之近景，強制標記為 `lip_sync: true` 並於 Gate 5 處理。

### Gate 4：SOTA 多語種自然配音與聲音複製
* **啟動前詢問（Swarm 加速選項）**：進入 Gate 4 時（可延伸至 Gate 5），**必須主動詢問使用者是否要開啟 `/swarm` 加速模式**（說明可讓語音生成／字幕校對與 Remotion 動態元件、FFmpeg 剪輯跨工種並行製作，大幅縮短等待時間）。
* **嚴禁未經同意降級為 `edge-tts`**：
  * **本機台灣國語首選**：`D:\BreezyVoice`（聯發科 `BreezyVoice-300M`，環境設 `HF_HUB_DISABLE_XET=1`，使用 `soundfile` 讀寫，且不加部分手動注音標記避免吞字）。
  * **本機/雲端其他 SOTA**：`F5-TTS`（參考音須 ≤ 12 秒以免截斷產生雜詞）、`IndexTTS2`（Hugging Face 8 維情感向量）、`Fish Speech` / `Higgs Audio v3` / `BlueMagpie`。
* **台詞時長與實聽鐵律**：每句配音秒數必須嚴格小於該鏡畫面秒數（預留 0.5 秒呼吸空白），且**必須經 `read_file` 實聽檢查無雜詞後**再給使用者試聽確認。

### Gate 5：動態合成、智能對嘴、字幕排版與成片驗收
* **啟動前詢問（Swarm 加速選項）**：若 Gate 4 尚未開啟 `/swarm`，進入 Gate 5 大量片段合成與字幕渲染前，**再次詢問使用者是否要開啟 `/swarm` 加速模式**，以並行準備 ImageGen 靜態素材、遠端影片生成片段、Remotion 動態與最終剪輯。
* **智能對嘴處理（僅針對 `lip_sync: true` 鏡頭，先以 `BreezyVoice` / `Fish Speech` 產出無雜音乾聲再對嘴）**：
  * **已有動態影片改對嘴（如 `MiniMax H3` 鏡頭）➔ 優先 `LatentSync 1.6`**：在雲端服務或遠端 GPU 主機執行，底層採 OpenAI Whisper 提取中文與台灣口音特徵、不破壞原片身體動作與運鏡；處理前務必將影片轉 `25fps`、音訊轉 `16kHz` 單聲道。
  * **靜態立繪／特寫直接開口說話 ➔ `Wan2.1 InfiniteTalk`**：在遠端 GPU 主機上的 ComfyUI `WanInfiniteTalkToVideo` 或雲端影片服務帶動點頭眨眼與肩頸微動，**務必掛載 `wav2vec2-chinese-base_fp16.safetensors`**（避免英文編碼器嘴型張不開），單段建議 81 影格以內。本機無獨顯時不執行此推理。
* **閘門確定性考卷（Gate 4/5 前必跑）**：
  ```bash
  python "<skill_dir>/scripts/verify_gate.py" --shotlist "01_script/shotlist.json" --voices-dir "04_voices"
  ```
* **混音與防閃退成片鐵律（`tw-ai-video-editor`）**：
  * 混音前所有音軌統一 `aresample=48000,aformat=channel_layouts=stereo`，人聲合流後必須使用 `asplit=2[vo_sc][vo_mix]` 分流給 `sidechaincompress` 與 `amix`（避免人聲遺失）。
  * FFmpeg 字幕燒錄必於純英文暫存目錄執行（避開 Windows `libass` 中文路徑 `0xC0000005` 閃退）；片尾標題字卡必加深色外框與陰影（`borderw=3:bordercolor=0x111827`）確保亮背景可讀性。
  * 輸出至 `05_output/` 後，必須抽幀以 `read_file` 實圖確認字幕無豆腐字、標題清晰，並抽音軌實聽確認人聲清晰正常。
