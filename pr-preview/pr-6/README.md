# travel-go-where

名古屋旅遊資料庫：收集自多條 YouTube 旅遊片嘅食店、景點、活動、酒店同零售店資料，全部附片中截圖。

- **片源 1**：吉田社長 Japan TV（樂吃購！日本 Chii & Yui）—《名古屋9間美食新選擇！早餐吃紅豆、關東煮加紅味噌｜鰻魚飯三吃・味噌豬排・手羽先・台灣拉麵》2026-10-02，35:37
  https://youtu.be/TXcEgVk4Hto
- **片源 2**：Maison CF・澳洲老華僑CF —《[名古屋 🇯🇵 English Sub] 2026 爆食地圖：實測 9 間名店！炭燒鰻魚飯 MVP 🏆 海水級鹹度味噌烏冬 ❌｜誠實避雷清單》2026-02-16，16:08
  https://youtu.be/IZIaltcpvUw
- **片源 3**：Double Xu —《連日本人都瘋狂的超美燈海名花之里！全日本最大的OUTLET好逛？日本COCO壱番屋居然有熱壓吐司？名古屋車站走路4分鐘住宿分享！》2024-01-11，17:37
  https://youtu.be/c5BG1kABIXU
- **片源 4**：Marco Sir —《EP1 - 名花之里 長島溫泉 一日遊 ‧ 名花之里值得去？‧湯浴之島開箱 ‧ 超好逛長島Outlet‧ 名古屋必食早餐 Cafe ‧ 當地人推介吞拿魚居酒屋》2024-05-30，20:22
  https://youtu.be/_41VYoJwoGE
- **網站**：https://foodprintcms.github.io/travel-go-where/ （GitHub Pages，網站直接讀 `data/travel-go-where.xlsx` 嚟顯示，讀唔到就用 `data.json` 做後備，兩者內容一致）
- **Excel**：`data/travel-go-where.xlsx`，得 2 個 sheet：
  - `Venues` — 31 個地點（venue_id V001–V031），欄位：`venue_id,main_category,name_ja,name_zh,category,area,address,access,hours,closed,phone,price_range,video_chapter,video_url,screenshot_file,google_maps_url,venue_note,source`。`main_category` 係主分類（食店／景點／活動／酒店／零售），`category` 係副分類
  - `Details` — 83 個細項（detail_id D001–D083），欄位：`detail_id,venue_id,item_ja,item_zh,item_type,price_jpy,price_note,tried_by_host,host_verdict,evidence_timestamp,evidence_quote,screenshot_file,note`。細項按主分類而定：食店係菜式，景點係亮點／門票／體驗，活動係場次／票價，酒店係房型／設施，零售係商品。One venue to many details，經 `venue_id` 對應
- **截圖**：`media/`，檔名即係項目編號（`V001.jpg`、`D001.jpg`…），全部係原片畫面截圖，版權屬原頻道所有，僅作資料整理參考。

## 網站用法

- **篩選**：主分類、副分類、地區三組全部可以多選（撳 chip，撳中咗會有剔），同組內係 OR、唔同組之間係 AND；加埋搜尋框一齊用。地區會拆開嚟對（例如地區寫「鶴舞／名古屋站（本店）」嘅地點，撳「鶴舞」或者「名古屋站」都會出）。撳「清除全部篩選」可以一次過清走晒，結果數目會即時顯示（例如「顯示 3 / 18 個地點」）。
- **卡片**：每張卡預設摺起，淨係見相、名、分類、地區同細項數目；撳「展開」先見地址、交通、營業時間、細項同證據，再撳「收起」摺返埋。上面有「展開全部／收起全部」；搜尋框有字時，符合嘅卡會自動展開。
- **連結**：每張卡入面有 Google Maps、睇原片（嗰個地點出自邊條片）、片中呢段（跳去片中嗰段時間）。

## 內容一覽（現時 31 個地點）

| 編號 | 地點 | 細項數 |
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
| V019 | 相鐵FRESA INN 名古屋站櫻通口（酒店） | 3 |
| V020 | CoCo壱番屋 名駅地下街店（咖哩飯） | 3 |
| V021 | 三井Outlet Park 爵士之夢長島（零售，長島／桑名市） | 1 |
| V022 | 金子半之助 爵士之夢長島店（天丼） | 2 |
| V023 | 名花之里（景點，長島／桑名市） | 9 |
| V024 | 名古屋京阪酒店（酒店） | 2 |
| V025 | 7-11便利店（便利店） | 1 |
| V026 | 久屋大通公園（景點） | 2 |
| V027 | dia coffee（喫茶店・早餐） | 2 |
| V028 | 名花之里（景點，再訪，4 月非燈飾期） | 4 |
| V029 | 長島溫泉 湯浴之島（溫泉） | 4 |
| V030 | 三井OUTLET PARK 爵士之夢長島（零售，再訪） | 1 |
| V031 | 大衆酒場ミチシルベ（居酒屋） | 5 |

## 誠實聲明

- 菜式名、主持評價及字幕引文來自影片 zh-Hant 自動字幕；地址、營業時間及價錢已用 Tabelog、HotPepper、tabemaro 等網上資料核實（詳見 Excel 內 `source`／`price_note` 欄）。
- 片中無提及的價錢一律標「未提及」，唔會估。外部參考價錢會註明來源及日期，店家價錢隨時會變，出發前請再確認。
- 有兩點未能從片中確認，已喺 Excel 註明：(1) 鰻富士去的是哪間分店（以本店為主記錄，同時列出名駅店）；(2) MATSUMURA 片中寫作 MATSUMARU，實店名為 MATSUMURA。
- 鴕鳥肉刺身主持試過但表示不會特別再點，Excel 內 `host_verdict` 如實記錄為「試過，但不會特別再點」，唔當推薦。
- 第二條片（Maison CF）係誠實排名：前 6 間推薦、後 3 間失望／避雷。V016 特上海鮮丼同大拖羅刺身、V017 味噌豬排（過鹹，食唔晒一半）、V018 大名味噌煮込烏冬（湯底過鹹，3/5 分）嘅負評已如實記錄，唔當推薦。
- 第二條片有幾點未能確認，已喺 Excel 註明：(1) V010 炭焼うな富士同第一條片 V006 係同一間店，已另立 V010 並註明重疊；(2) V017 去的是某 Outlet 美食街分店，片中無講邊間，地址暫用本店＋註明；(3) V013 營業時間未核實；(4) 第二條片 zh-Hant 字幕因 YouTube 429 攞唔到，transcript 用英文字幕，日文菜名另有畫面中文字幕對照。
- 第三條片（Double Xu）有幾點未能確認，已喺 Excel 註明：(1) V021 三井Outlet Park 爵士之夢長島同 V023 名花之里位於三重縣桑名市，唔係名古屋市內；(2) V020 CoCo壱番屋營業時間各來源有出入（Tabelog 08:00–21:00、Retty 08:00–21:30、2026 年 blog 8:00–22:00），出發前請確認；(3) V019 酒店主持口述「每晚約 2,000 出」未講明貨幣，疑為台幣；(4) V022 金子半之助營業時間未核實（美食廣場時段已註明）、V019 酒店電話未核實；(5) 名花之里套票 2023 年價錢未核實，只用現行近鐵官網價作參考；(6) 主持口中嘅「鰻魚」實為穴子（星鰻），已註明。
- 第三條片有兩項負面／未體驗記錄：V023 松坂牛章魚燒主持話「唔係好推」（不推薦）；富士山展望台（Island Fuji）主持因為排隊人龍太長而放棄，未親身體驗，Excel 內 `tried_by_host` 記為「否」。
- 第四條片（Marco Sir）完全冇字幕（連自動字幕都冇），transcript 係 faster-whisper 由音頻轉出嚟嘅廣東話逐字稿（763 段），引文以畫面燒入字幕為準。有幾點未能確認，已喺 Excel 註明：(1) V031 大衆酒場ミチシルベ分店未確認（片中話名古屋站 Wing、Maruei Galeria 3 樓，另有一間「大人の大衆酒場ミチシルベ」喺榮 3-9-1）；(2) V027 dia coffee 營業時間各來源有出入（Google 話星期一至四 6:00–17:00、星期五至日休，舊食評話 6:00–20:00、星期日及假期休）；(3) V026 刺身外賣店名未確認（畫面標籤顯示「下一色」，口述疑似「夏之一式」）、炸豬排外賣店名片中未提；(4) V031 蟹肉忌廉可樂餅菜名未完全確認（片中冇講名，按畫面判斷）；(5) 刺身外賣盒 ¥400 係片中港幣 $20 換算，日圓價片中未提；(6) V029 溫泉內不能拍攝，片中畫面用長島 Resort 官方頻道影片；(7) V028 名花之里同 V021／V030 Outlet 係再訪，同 V023／V021 係同一間店，已另立 V028／V030 並註明，主持評價唔同（名花之里今次失望）。
- 第四條片有幾項負面／失望記錄：V028 名花之里整體失望（粉蝶花田唔震撼、秋海棠溫室只係一片綠色，「一次就夠」）；V031 蟹肉忌廉可樂餅半負評（忌廉太多、蟹肉太少、皮唔夠脆）。已如實記錄，唔當推薦。

## 更新流程（Branch → PR → Preview → Merge）

Master data（Excel）係最重要，每次有新 YouTube 片就跟呢個流程 update，唔會直接改 `main`：

1. **開 branch**：branch 名用該 YouTube 片嘅 video ID（例如 `TXcEgVk4Hto`）。同一條片第二次 update 要加後綴，例如 `TXcEgVk4Hto-2`。
2. **喺 branch 上 update**：按既定做法提取（真睇字幕＋逐格截圖＋網上核實地址／營業時間／價錢，價錢未提及唔估），更新 `data/travel-go-where.xlsx`、`data.json` 及 `media/` 截圖，ID 順序延續（現時 V001–V031、D001–D083，下一條片由 V032、D084 開始）。新地點要填 `main_category`（食店／景點／活動／酒店／零售），細項用 `item_*` 欄位。
3. **開 PR 去 `main`**：開 PR 嗰陣會自動出一個預覽站，Action 會喺 PR 留言貼 link，格式係 `https://foodprintcms.github.io/travel-go-where/pr-preview/pr-<PR編號>/`，入面係嗰個 branch 嘅真版，可以撳、可以試搜尋同篩選。PR close 或者 merge 之後預覽會自動清走。
4. **PR 前 test 清楚**：核實 Excel 同 `data.json` 數目一致、venue 同 detail 對得上、每張圖存在同有效、啲 link 啱、再上預覽站親身睇一次。
5. **Merge 去 `main`**：merge 後 Deploy workflow 會自動將 `main` 嘅內容發佈去 `gh-pages` 分支，GitHub Pages 隨之更新，唔駛人手 update。

`gh-pages` 係發佈用分支，由 Action 自動管理，唔好人手直接改。網站本身係靜態站，直接讀 Excel，唔經 build step。
