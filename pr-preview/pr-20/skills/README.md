# skills/ — 給 AI 助手的文件

呢個 folder 係俾 agent（AI 助手）睇嘅，**唔係俾網站用**，網站唔會讀呢啲檔。入面係 travel-go-where 呢個 repo 嘅完整工作手冊：點提取、點更新、點發佈、點做 Google Maps 同步。

## 邊份係咩

| 文件 | 內容 | 幾時讀 |
|---|---|---|
| `travel-go-where.md` | 完整工作手冊：項目簡介、提取做法、資料格式、隱藏功能、更新流程、驗證清單、已知限制 | **每次做嘢之前必讀**，係最權威嗰份 |
| `google-maps-sync.md` | Google Maps Saved bookmark 同步程序 | 淨係用戶叫你做 bookmark sync 嗰陣先讀 |

## 新 agent 閱讀次序

1. 先讀呢份 `README.md`（即係你而家睇緊呢份）。
2. 再讀 `travel-go-where.md` 全份，唔好跳住讀。
3. 如果任務係 Google Maps bookmark sync，再讀 `google-maps-sync.md`。
4. Repo 根目錄嘅 `README.md` 係 user-facing 摘要（講俾人睇個網站有咩內容），唔係執行指示；有衝突嗰陣，**以 `travel-go-where.md` 為準**。

## 文件更新規則

- 改咗流程（例如 schema、merge 規則、驗證清單），要同步改 `travel-go-where.md`；改咗網站用法，repo 根目錄 `README.md` 都要跟住改。
- 現況數字（地點／細項數目、ID 範圍）會隨每次 update 變，改完要喺 `travel-go-where.md` 嘅「現況」一節更新埋，註明日期。
- `google-maps-sync.md` 標明「未試行」嗰陣，唔好當佢係已驗證嘅做法；試行成功後先可以去掉呢個標示。

## 呢個 repo 入面有咩

- `index.html` — 網站本身（單一檔案，靜態站，直接讀 Excel）
- `data/travel-go-where.xlsx` — Master data（最重要）
- `data.json` — 同一份資料嘅 mirror，俾網站做後備
- `media/` — 截圖，檔名即係項目編號
- `.github/workflows/` — 預覽＋發佈 workflow（經 API 改唔到，要經網頁版）
- `skills/` — 呢個 folder（agent 手冊）

留意：建造 script `build_data.py` 喺 repo 嘅 `scripts/` 入面（2026-12-11 放入），係權威數據來源；但佢讀截圖靠本地各 video 資料夾嘅 `frames/`，嗰啲 frame 唔喺 repo 入面，所以單靠 repo 重建唔到全部 media，Excel 係後備。詳見 `travel-go-where.md`。
