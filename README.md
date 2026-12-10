# travel-go-where

名古屋美食整理：YouTube 片《名古屋9間美食新選擇！》入面提及的食店，以及主持試過及推薦的菜式，全部附片中截圖。

- **片源**：吉田社長 Japan TV（樂吃購！日本 Chii & Yui）—《名古屋9間美食新選擇！早餐吃紅豆、關東煮加紅味噌｜鰻魚飯三吃・味噌豬排・手羽先・台灣拉麵》2026-10-02，35:37
  https://youtu.be/TXcEgVk4Hto
- **網站**：https://foodprintcms.github.io/travel-go-where/ （GitHub Pages，網站直接讀 `data/travel-go-where.xlsx` 嚟顯示，讀唔到就用 `data.json` 做後備，兩者內容一致）
- **Excel**：`data/travel-go-where.xlsx`，得 2 個 sheet：
  - `Venues` — 9 間食店（venue_id V001–V009）
  - `Details` — 28 道菜式／手信（detail_id D001–D028），one venue to many details，經 `venue_id` 對應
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

## 誠實聲明

- 菜式名、主持評價及字幕引文來自影片 zh-Hant 自動字幕；地址、營業時間及價錢已用 Tabelog、HotPepper、tabemaro 等網上資料核實（詳見 Excel 內 `source`／`price_note` 欄）。
- 片中無提及的價錢一律標「未提及」，唔會估。外部參考價錢會註明來源及日期，店家價錢隨時會變，出發前請再確認。
- 有兩點未能從片中確認，已喺 Excel 註明：(1) 鰻富士去的是哪間分店（以本店為主記錄，同時列出名駅店）；(2) MATSUMURA 片中寫作 MATSUMARU，實店名為 MATSUMURA。
- 鴕鳥肉刺身主持試過但表示不會特別再點，Excel 內 `host_verdict` 如實記錄為「試過，但不會特別再點」，唔當推薦。
