# travel-go-where — Agent 工作手冊

> 寫俾 agent 睇嘅執行手冊。讀之前先睇 `skills/README.md`。有衝突嗰陣，以呢份為準。

## 1. 項目簡介＋現況

- **項目**：名古屋旅遊資料庫。由多條 YouTube 旅遊片提取食店、景點、活動、酒店、零售店資料，每項附片中截圖。
- **Repo**：https://github.com/foodprintcms/travel-go-where（GitHub 帳戶 foodprintcms，公開）
- **網站**：https://foodprintcms.github.io/travel-go-where/（GitHub Pages，直接讀 Excel，`data.json` 做後備）
- **現況（2026-12-15）**：166 個地點（V001–V166）、466 個細項（D001–D466）、632 張圖、16 條片源（另有非影片來源 V117–V123 MUJI／Dior 用戶清單、V145–V150 HARBS 市區後備分店）。**下一條片由 V167、D467 開始。**
- **Master data 係 Excel**（`data/travel-go-where.xlsx`），係最重要；`data.json` 係同一份資料嘅 mirror，每次同 Excel 一齊重新生成。
- **建造 script 喺 repo 嘅 `scripts/` 入面**（2026-12-11 放入，`scripts/build_data.py`；唯一外部依賴係 openpyxl）：改入面嘅 `VENUES`／`DETAILS`／frame mapping 再跑一次，**唔好人手改 Excel**。跑完要核實數目同 `data.json` 一致。留意：script 讀截圖靠本地各 video 資料夾嘅 `frames/`，嗰啲 frame 唔喺 repo 入面，所以放入 repo 係保住權威數據，唔係令新 agent 單靠 repo 就重建到全部 media；Excel 仍然係後備。本地工作目錄 `travel-go-where-work/` 嘅 `build_data.py` 同 repo 版要保持同步。
- **工作目錄**：`travel-go-where-work/` 入面每條片有自己嘅 folder（例如 `video5-lBW2-g8X1Tw/`），入面有 `extract.json`、截圖 `frames/`、transcript。呢啲係提取過程嘅歷史記錄，唔係 repo 一部分。

## 2. 提取做法（每條新片照做）

1. 用 yt-dlp 攞 metadata／chapters，zh-Hant 自動字幕 parse 做有時間碼嘅 transcript；下載 360p 片，用 ffmpeg 逐格抽 frame。
2. **每張截圖要親眼對過先用**——對返片中畫面、價錢牌、店招，唔好齋信檔名。
3. 每個地點、每道主持試過／推薦嘅菜式都要有相關截圖。唔只食店：景點、活動、酒店、零售店都要提取。**範圍規則（2026-12-11，用戶要求）：公園、寺廟、商店街（通常叫 xx通）、溫泉都要納入，唔好因為太普通就 ignore，要用旅客角度去睇件事。**
4. 每個地點要定 `main_category`：食店／景點／活動／酒店／零售（唔屬於呢五類就填「其他」）。
5. 地址、營業時間、價錢要上網核實（Tabelog、HotPepper、官方網站等），唔好齋信字幕。景點門票、活動票價、酒店房價一樣要核實，唔好估。
6. 用戶有機會只要求提取某幾間（例如第五條片只抽兩間 Chikawa 店）：照用戶講嘅範圍做，片中其他地點一律唔要，並喺提取記錄註明範圍。

### 誠實規則（唔可以違反）

- 片中無提及嘅價錢一律標「未提及」，唔估；外部參考價要註明來源及日期。
- 主持試過但表示唔會再點嘅菜式，`host_verdict` 如實記錄，唔當推薦。
- 分店未確認、片中店名拼法同實店有出入，全部喺 Excel 註明。
- 再訪（同一間店喺另一條片再出現）要另立新 venue ID，並註明同邊個舊 ID 係同一間店。
- 冇字幕嘅片：用 faster-whisper 由音頻轉錄（`language="zh"`，`language="yue"` 會出亂碼），引文以畫面燒入字幕為準。

## 3. 資料格式

Excel `data/travel-go-where.xlsx`，得 2 個 sheet：

- `Venues`：`venue_id,main_category,name_ja,name_zh,category,area,address,access,hours,closed,phone,price_range,video_chapter,video_url,screenshot_file,google_maps_url,venue_note,source,hidden`。`main_category` 係主分類，`category` 係副分類。
- `Details`：`detail_id,venue_id,item_ja,item_zh,item_type,price_jpy,price_note,tried_by_host,host_verdict,evidence_timestamp,evidence_quote,screenshot_file,note,hidden`。`item_*` 係通用細項（食店＝菜式／手信、景點＝亮點／門票／體驗、活動＝場次／票價、酒店＝房型／設施、零售＝商品）。
- One venue to many details，經 `venue_id` 對應。ID 順序延續，唔可以重用舊 ID。
- 截圖放 `media/`，檔名即係項目編號（`V010.jpg`、`D029.jpg`…）。**frame 檔名要 video-specific**（例如 `V5_new*`、`D5_new*`），唔可以用 `V_new*`／`D_new*` 呢種通用名，否則唔同 video 會撞名覆蓋。
- `data.json` 兩邊都有 `hidden` 欄，同 Excel 一致。
- `video_chapter` 寫時間段（例如 `11:44–12:57`），網站「片中呢段」掣會用佢嚟計秒數跳片；如果開頭唔係時間，條 link 會壞。`video_url` 用 plain 片 link（唔加 `?t=`），網站會自己加時間參數。
- `google_maps_url`：優先用 venue dict 入面寫明嘅連結，否則由地址計出嚟。

### `hidden` 欄（兩 sheet 最後一欄）

- `"是"` ＝ 預設隱藏，`""` ＝ 顯示。現時全部為 `""`。
- Venues 用 `v.get("hidden","")` 讀（舊項目預設顯示）；Details 支援 tuple 可選第 13 個元素（同 `tried_by_host` 第 12 個元素做法一樣）。
- 整理數據嗰陣可以預設 mark（例如已結業、重複收錄），但唔好無故隱藏正常地點。

## 4. 網站（`index.html`，單一檔案，唔用 build step）

- 標題係「名古屋旅遊資料庫」，片源清單、數目全部動態生成，唔寫死。
- Filter：主分類／副分類／地區三組多選 chips（`<button class=chip aria-pressed>`，顯示名＋數目），同組 OR、唔同組 AND，有「清除全部篩選」同結果數目。副分類來源係 venue.category＋detail.item_type；一間地點符合副分類條件如果佢嘅 category 被揀中，或者佢任何一個細項嘅 item_type 被揀中。地區會拆 token 比對：`area` 用 ／分隔、括號內係備註（例如「鶴舞／名古屋站（本店）」同時計入鶴舞同名古屋站），唔用 raw 字串精確比對。
- 卡片預設摺起（淨摘要＋「展開」掣），有「展開全部／收起全部」；搜尋有字時符合嘅卡自動展開。連結列喺每張卡入面：Google Maps、睇原片（video_url）、片中呢段（timestamp）。

### 隱藏功能規則

- 每張卡同每個細項有「隱藏」掣，即撳即生效，寫入 localStorage（`tgw-hidden-v1`：`{v:[],d:[],uv:[],ud:[]}`，uv／ud 係本地解除咗 Excel 隱藏嘅 ID）。
- 生效邏輯：`venueHidden = (excelHidden && !locallyUnhidden) || locallyHidden`，細項同理。
- 隱藏地點＝成張卡唔顯示；一間地點細項全部隱藏晒，張卡都唔顯示。Filter 數目、結果數目、搜尋、展開全部全部只計可見嘅；狀態文字有隱藏先加「另有 n 個隱藏項目（地點 x 間、細項 y 項）」。
- Filter 區有「睇隱藏（n）」toggle（n=0 時 disabled）：入面只顯示隱藏項目——地點本身隱藏嘅顯示晒全部細項，否則只顯示隱藏細項；每項有「解除隱藏」掣；其他 filter／搜尋喺入面照用（範圍限於隱藏集）；展開全部只作用於目前顯示緊嘅卡。無隱藏嗰陣自動返去正常 view。
- 「下載 Excel（已排除隱藏項目）」掣用已載入嘅 SheetJS 即場生成 Venues／Details 兩 sheet（欄位順序同 build_data.py 一致，包 `hidden` 欄），只包未隱藏嘅地點同佢哋嘅未隱藏細項；兩個 view 下載嘅都係同一套非隱藏內容。data.json 後備模式一樣支援 hidden。

## 5. 更新流程（Branch → PR → Preview → Merge）

1. **唔會直接改 `main`。** 每次 update 前開 branch，branch 名用該 YouTube 片嘅 video ID（例如 `TXcEgVk4Hto`）；同一條片第二次 update 加後綴，例如 `TXcEgVk4Hto-2`。非影片改動（例如加功能）用描述性 branch 名，例如 `feature-hidden`。
2. **推檔**：文字檔（`index.html`、`README.md`、`data.json`、`skills/`；`.github/workflows/` 除外）經 GitHub connector `push_files` 推去 branch；二進制檔（`media/` 截圖、`data/travel-go-where.xlsx`）connector 推唔到，要經 GitHub 網頁上載入該 branch。
3. **開 PR 去 `main`**。PR 前 test 清楚（見第 6 節）。
4. **預覽**：開 PR 會自動出預覽站，Action 會喺 PR 留言貼 link，格式係 `https://foodprintcms.github.io/travel-go-where/pr-preview/pr-<PR編號>/`，入面係嗰個 branch 嘅真版。去預覽站親身睇一次（狀態文字、數目、啲相）。
5. **Merge 規則：用戶睇完預覽話 okay，先至撳 merge PR。唔會 test 完自己 merge。**
6. Merge 後 Deploy workflow 會自動將 `main` 內容發佈去 `gh-pages` 分支，Pages 隨之更新，唔駛人手 update。Merge 後核實正式站一次，同埋預覽 link 應該返 404（PR close 後自動清走）。

### Repo 基建（已經設定好，正常唔使郁）

- Pages source：Deploy from a branch，分支 `gh-pages`（由 Action 自動管理，唔好人手直接改）。Actions 權限：Read and write。
- `.github/workflows/preview.yml`：`rossjrw/pr-preview-action@v1`，PR 預覽（`wait-for-pages-deployment: true`）。
- `.github/workflows/deploy.yml`：`JamesIves/github-pages-deploy-action@v4`，`folder: .`、`branch: gh-pages`、`clean-exclude: pr-preview/`、`force: false`（唔可以 force-push，否則會刪走啲預覽）。
- 公開 repo，0 協作者，得 foodprintcms 有寫入權；branch ruleset「Protect main」（只針對 `main`）：一定要經 PR 先可以 merge、禁 force push、禁刪 branch，唔要求批准（得一個人，要求批准會令擁有人自己 merge 唔到自己個 PR）。`gh-pages` 唔受保護，deploy workflow 照常運作。

## 6. 驗證清單（每次 update 完逐項剔）

- [ ] Excel 兩 sheet、欄位、數目正確；`data.json` 數目一致
- [ ] 每個 venue／detail 都有截圖，檔名對 ID；無 orphan detail、無 venue 無 detail
- [ ] 舊資料無改過（抽查舊 venue 名、舊細項價錢、`tried_by_host`）
- [ ] 預覽站顯示「已直接讀取 Excel：X 個地點、Y 個細項」，卡數目啱，啲相無破圖；試埋 filter 多選、展開／收起、搜尋
- [ ] 用戶睇完預覽話 okay 先 merge
- [ ] Merge 後正式站再驗一次，預覽 link 返 404

## 7. 已知限制（唔好再撞同一塊板）

- GitHub App 經 API 開唔到新 repo（403，要經 GitHub 網頁版開倉）；經 API 建立／修改 `.github/workflows/` 下面嘅檔案會 403（App 無 Actions 權限，要經網頁版）；connector `push_files` 推唔到二進制檔（截圖、xlsx 要經 GitHub 網頁上載）。
- `push_files` 要用 NUL 分隔嘅 paths manifest（`--source-dir`＋`--paths-file`）；經 `call-tool --arguments-json` 傳檔案內容會「Argument list too long」。
- `merge_pull_request` 參數係 `pullNumber`（camelCase），唔係 `pull_number`。
- PR 開出嚟有機會係 Draft，MCP 無 mark-ready 工具，要經 GitHub 網頁版撳 Ready for review 先 merge 得（有時之後檢查會發現已經係 Ready，可能係之前睇錯）。
- 預覽 URL 喺部署完成之前係 404，要等部署跑完（約 1 分鐘）先判斷。
- Merge 後正式站約 10–15 分鐘先出新版（GitHub Pages 快取，Excel 檔本身個 URL 冇變，`?v=` 唔會 bust 到）。驗嗰陣先讀 `gh-pages` 嘅 `data.json`／查 xlsx 大小，唔好一見舊版就當部署失敗。
- **Runtime restart 可以打斷等緊批准嘅 push／merge**：批准卡可能仲喺度，但原來嗰個 call 已經停咗，批咗都唔會執行。每次遇到 restart，要先查 branch／PR 實際狀態，確認未做先重做，唔好假設已經做咗。
- `/tmp` 係短暫嘅，測試 harness（jsdom）唔見咗要重建（`npm install jsdom xlsx`）；jsdom 要用 `runScripts:'outside-only'`，先 mock `window.fetch` 再 eval inline script，xlsx fetch 拋錯會行 data.json 後備。
- Deploy commit 有時會顯示 failure mark，但 deploy run 同 pages-build-deployment 本身成功、內容正確——先查 run 狀態，唔好齋信個 mark。
