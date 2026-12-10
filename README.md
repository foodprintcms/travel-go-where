# travel-go-where

名古屋美食整理：YouTube 片《名古屋9間美食新選擇！》入面提及的食店，以及主持試過及推薦的菜式，全部附片中截圖。

- **片源 1**：吉田社長 Japan TV（樂吃購！日本 Chii & Yui）—《名古屋9間美食新選擇！早餐吃紅豆、關東煮加紅味噌｜鰻魚飯三吃・味噌豬排・手羽先・台灣拉麵》2026-10-02，35:37
  https://youtu.be/TXcEgVk4Hto
- **片源 2**：Maison CF・澳洲老華僑CF —《[名古屋 🇯🇵 English Sub] 2026 爆食地圖：實測 9 間名店！炭燒鰻魚飯 MVP 🏆 海水級鹹度味噌烏冬 ❌｜誠實避雷清單》2026-02-16，16:08
  https://youtu.be/IZIaltcpvUw
- **網站**：https://foodprintcms.github.io/travel-go-where/ （GitHub Pages，網站直接讀 `data/travel-go-where.xlsx` 嚟顯示，讀唔到就用 `data.json` 做後備，兩者內容一致）
- **Excel**：`data/travel-go-where.xlsx`，得 2 個 sheet：
  - `Venues` — 18 間食店（venue_id V001–V018）
  - `Details` — 44 道菜式／手信（detail_id D001–D044），one venue to many details，經 `venue_id` 對應
- **截圖**：`media/`，檔名即係項目編號（`V001.jpg`、`D001.jpg`…），全部係原片畫面截圖，版權屬原頻道所有，僅作資料整理參考。

## 內容一覽

| 編號 | 食店 | 菜式數 |
|---|---|---|
| V001 | BUCYO COFFEE 部長咖啡（名古屋站） | 4 |
| V002 | 島正（伏見） | 3 |
| V003 | MaxValu太閤店（名古屋站，手信超市） | 4 |
| V004 | かちてば（榮，手羽先） | 3 |
| V005 | カツレツMATSUMURA（名古屋站，炸豬排） | 2 |
| V006 | 炭焼うな富士（鰻魚飯三吃） | 4 |
| V007 | お馬のおやこ（大須，居酒屋） | 4 |
| V008 | 台灣拉麵 江樂 名駅店 | 2 |
| V009 | Shisha Cafe Lounge Neom（榮，地球咖啡廳） | 2 |
| V010 | 炭焼うな富士（鶴舞／名古屋站，鰻魚飯三吃） | 2 |
| V011 | cafe MARU（円頓寺，溝紋布甸咖啡店） | 2 |
| V012 | Coffee House KAKO 花車本店（名古屋站） | 1 |
| V013 | 惠亭（名古屋站，味噌豬排） | 1 |
| V014 | 丸屋本店 中部國際機場店 | 2 |
| V015 | 鳥開総本家 栄ラシック店（榮） | 4 |
| V016 | 地魚食堂 てるてる（柳橋中央市場） | 2 |
| V017 | 矢場とん（Outlet 美食街分店，分店未確認） | 1 |
| V018 | 山本屋総本家 JR名古屋駅店 | 1 |

## 誠實聲明

- 菜式名、主持評價及字幕引文來自影片 zh-Hant 自動字幕；地址、營業時間及價錢已用 Tabelog、HotPepper、tabemaro 等網上資料核實（詳見 Excel 內 `source`／`price_note` 欄）。
- 片中無提及的價錢一律標「未提及」，唔會估。外部參考價錢會註明來源及日期，店家價錢隨時會變，出發前請再確認。
- 有兩點未能從片中確認，已喺 Excel 註明：(1) 鰻富士去的是哪間分店（以本店為主記錄，同時列出名駅店）；(2) MATSUMURA 片中寫作 MATSUMARU，實店名為 MATSUMURA。
- 鴕鳥肉刺身主持試過但表示不會特別再點，Excel 內 `host_verdict` 如實記錄為「試過，但不會特別再點」，唔當推薦。
- 第二條片（Maison CF）係誠實排名：前 6 間推薦、後 3 間失望／避雷。V016 特上海鮮丼同大拖羅刺身、V017 味噌豬排（過鹹，食唔晒一半）、V018 大名味噌煮込烏冬（湯底過鹹，3/5 分）嘅負評已如實記錄，唔當推薦。
- 第二條片有幾點未能確認，已喺 Excel 註明：(1) V010 炭焼うな富士同第一條片 V006 係同一間店，已另立 V010 並註明重疊；(2) V017 去的是某 Outlet 美食街分店，片中無講邊間，地址暫用本店＋註明；(3) V013 營業時間未核實；(4) 第二條片 zh-Hant 字幕因 YouTube 429 攞唔到，transcript 用英文字幕，日文菜名另有畫面中文字幕對照。

## 更新流程（Branch → PR → Preview → Merge）

Master data（Excel）係最重要，每次有新 YouTube 片就跟呢個流程 update，唔會直接改 `main`：

1. **開 branch**：branch 名用該 YouTube 片嘅 video ID（例如 `TXcEgVk4Hto`）。同一條片第二次 update 要加後綴，例如 `TXcEgVk4Hto-2`。
2. **喺 branch 上 update**：按既定做法提取（真睇字幕＋逐格截圖＋網上核實地址／營業時間／價錢，價錢未提及唔估），更新 `data/travel-go-where.xlsx`、`data.json` 及 `media/` 截圖，ID 順序延續（V010…、D029…）。
3. **開 PR 去 `main`**：開 PR 嗰陣會自動出一個預覽站，Action 會喺 PR 留言貼 link，格式係 `https://foodprintcms.github.io/travel-go-where/pr-preview/pr-<PR編號>/`，入面係嗰個 branch 嘅真版，可以撳、可以試搜尋同篩選。PR close 或者 merge 之後預覽會自動清走。
4. **PR 前 test 清楚**：核實 Excel 同 `data.json` 數目一致、venue 同 detail 對得上、每張圖存在同有效、啲 link 啱、再上預覽站親身睇一次。
5. **Merge 去 `main`**：merge 後 Deploy workflow 會自動將 `main` 嘅內容發佈去 `gh-pages` 分支，GitHub Pages 隨之更新，唔駛人手 update。

`gh-pages` 係發佈用分支，由 Action 自動管理，唔好人手直接改。網站本身係靜態站，直接讀 Excel，唔經 build step。
