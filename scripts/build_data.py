#!/usr/bin/env python3
"""Build travel-go-where repo: Excel (Venues + Details), data.json, media/ from video frames.
Schema (2026-12-11 redesign, multi-category database): Venues gains main_category
  (食店/景點/活動/酒店/零售); Details dish_ja/dish_zh/dish_type renamed item_ja/item_zh/item_type
  (generic items: dishes for 食店, highlights/tickets for 景點, sessions/prices for 活動,
  room types/facilities for 酒店, products for 零售). All existing venues are 食店.
Source video 1: https://youtu.be/TXcEgVk4Hto
  Yoshida Japan TV / 樂吃購!日本《名古屋9間美食新選擇!》2026-10-02, 35:37, Chii & Yui
  Transcript: yt-dlp zh-Hant auto-subs. Addresses/hours/prices cross-checked by web search
  2026-12-10; prices NOT stated in the video are marked 未提及 / 外部參考, never invented.
Source video 2: https://youtu.be/IZIaltcpvUw
  Maison CF・澳洲老華僑CF《[名古屋 English Sub] 2026 爆食地圖：實測 9 間名店!》2026-02-16, 16:08, CF
  Transcript: yt-dlp auto-subs (en; yue-HK file carries the same English text; zh-Hant
  translation blocked by YouTube 429 at fetch time). Addresses/hours/prices cross-checked
  by web search 2026-12-10; same honesty rules. Note: video 2's #1 (炭焼うな富士) is the
  SAME restaurant as video 1's V006, kept as a separate venue entry (V010) with a note.
  Frames for video 2 live in video2/frames2/ (separate from frames/); every frame was
  eyeballed before use.
Source video 3: https://youtu.be/c5BG1kABIXU
  Double Xu《連日本人都瘋狂的超美燈海名花之里！全日本最大的OUTLET好逛？日本COCO壱番屋居然有熱壓吐司？名古屋車站走路4分鐘住宿分享！》2024-01-11, 17:37
  Transcript: yt-dlp official zh-TW subs (449 lines). Addresses/hours/prices cross-checked
  by web search 2026-12-11; same honesty rules. First non-restaurant venues: hotel (V019),
  retail Outlet (V021), attraction (V023). Note: Outlet + 名花之里 are in Kuwana, Mie —
  NOT Nagoya city. Island Fuji (D056) was NOT tried by the host (gave up on the queue);
  its tried_by_host is 否.
  Frames for video 3 live in video3-c5BG1kABIXU/frames/; every frame was eyeballed before use.
Source video 5: https://youtu.be/lBW2-g8X1Tw
  醉旅宿 Merry Journey《名古屋榮商圈購物地圖｜2026名古屋最新開幕百貨、只能逛一間就選這裡！》2026-08-20, 15:47
  Transcript: yt-dlp official zh-Hant subs (394 lines). Scope: ONLY the two Chiikawa shops
  (Chiikawa Land 名古屋PARCO店 V032, ちいかわ焼き 名古屋パルコ店 V033); everything else
  in the video is NOT extracted. Addresses/hours/prices cross-checked by web search
  2026-12-11; same honesty rules. 6 taiyaki flavours all ¥350 tax-incl (price board
  verified on screen); the host did NOT try any of them (tried_by_host 否).
  Frames for video 5 live in video5-lBW2-g8X1Tw/frames/ (renamed V5_new*/D5_new* to avoid
  colliding with video 3 frame names); eyeballed. D_new4–D_new9 are byte-identical
  (one frame showing all six taiyaki + the 350円 price board), shared by D088–D093 by design.
Source video 6: https://youtu.be/Mi8o6COkGAU
 旅玩家 (ZZ's Travel)《名古屋自由行 Vlog｜名古屋推薦酒店。名古屋必去景點。名古屋必吃美食。
 名古屋必買特產｜名古屋旅遊購物攻略｜Nagoya Japan Travel Vlog》2025-12-22, 35:03
 Transcript: NO subtitles at all (manual or auto); faster-whisper (small, language=zh) audio
 transcript contains only the burned-in subtitle credit, so all quotes come from eyeballed
 burned-in Chinese/English subtitles on screenshots. Scope: full video, all categories
 (incl. parks, shrines/temples, shopping streets xx通, onsen — new scope rule 2026-12-11:
 include them, do not skip as 'too ordinary'; judge as a traveller). Revisits kept as
 separate venues: Outlet (V038; V021/V030 before) and 山本屋總本家 JR名古屋站店 (V057;
 V018 before). This video confirms V017 矢場とん branch = 長島Outlet美食廣場店
 (V017 note updated). Timeliness warnings: 名鐵百貨店本店 closed end of Feb 2026;
 Oasis 21 水の宇宙船 closed 2026-11-04 to 2027-04-30 for maintenance; 名古屋城
 admission ¥1,000 from 2026-10-01; PARCO 南館 closes 2027-02-28. 70 details but only
 15 D6 detail frames — the rest share their venue hero frame by design.
 Frames for video 6 live in video6-Mi8o6COkGAU/frames/ (V6_new*/D6_new*); eyeballed.
Source video 7: https://youtu.be/GDO78xs1nTE
 風信子與旦那《超划算! 還未過度旅遊的日本太好玩啦~【日本中部: 名古屋&三重】一家大小Happy又刺激的5日4夜行程攻略&路線》2026-07-20, 40:47
 Transcript: yt-dlp manual zh-HK subs (1096 lines). Scope: user excluded ALL of Mie (三重) and LEGOLAND
 (LEGOLAND Japan + LEGOLAND Japan Hotel) — 2 Legoland + 9 Mie items excluded, plus airport closing and
 transport-tips segment (not places). 9 venues V060–V068, 28 details D165–D192, all new (no revisits;
 KAKO is a different branch from V012 花車本店 and MARUYA is 名駅3丁目店, not V014 airport shop).
 Uncertainties: KAKO branch NOT fully confirmed (no branch named in video; judged Yanagibashi by
 appearance/route, but Hanache hon-ten cannot be 100% ruled out — delete this card if confirmed as
 hon-ten); 犬山城下町 4 food stall names unconfirmed; 犬山城 admission ¥550 per official source
 (rumoured rise to ¥1,000 not confirmed); HAERA was not yet open at filming time. 28 details but
 only 27 D7 detail frames — the rest share their venue hero frame by design.
 Frames for video 7 live in video7-GDO78xs1nTE/frames/ (V7_new*/D7_new*); eyeballed. A fast-seek
 frame error was caught and fixed (md5 cross-checked) before merge.
Source video 8: https://youtu.be/gC8cN8Weqzk
 Yuitabi《【名古屋ひとり旅】名古屋のグルメと観光を楽しむ1泊2日🏯｜美味しいグルメを堪能｜ぴよりんvillage🐥｜コンパル｜あつた蓬莱軒｜熱田神宮｜名古屋城【Nagoya Vlog】》2026-08-19, 26:01
 Transcript: yt-dlp auto-subs (zh-Hant is auto-translated with mistranslations, e.g. ひつまぶし
 rendered as 雞翅, so evidence_quote uses the Japanese originals cross-checked against the
 zh-Hant transcript). 12 venues V069–V080, 28 details D193–D220. Revisits kept as separate
 venues: 大須商店街 (V069; V050 before), 熱田神宮 (V072; V048 before), 綠洲21 (V074; V040
 before), 名古屋城 (V077; V054 before). 矢場とん金鯱橫丁店 (V078) is a different branch from
 V017 (長島Outlet美食廣場店). Only 3 prices are confirmed in-video (コンパル炸蝦三明治 ¥1,200,
 新雀御手洗團子 ¥100, 名古屋城御城印 ¥300); all other prices are external references with
 source/date noted. Uncertainties: opening-hours sources differ for コンパル and 新雀;
 ぴよりんvillage phone not found; Oasis 21 水の宇宙船 closed 2026-11-04 to 2027-04-30 for
 maintenance; 名古屋城 admission ¥1,000 is the post-2026-10-01 price (filmed before the rise).
 Also fixed old cards V054/V055 access: 市役所站 renamed 名古屋城站 in 2023 (access only, no other
 V054 field changed). 28 details but only 22 D8 detail frames — 6 details share their venue
 hero frame by design (no D8_new1 frame exists).
 Frames for video 8 live in video8-gC8cN8Weqzk/frames/ (V8_new*/D8_new*); eyeballed.
Source video 9: https://youtu.be/GXJAJeDhK7Q
 叔叔出行了《【日本走走】人生必看！「名花之里」日本最大燈光秀 & 必吃鰻魚飯 #なばなの里》2026-02-01, 8:15
 Transcript: NO subtitles at all (manual or auto); faster-whisper (small, language=zh)
 transcript has errors (e.g. 名古屋作「民古屋」、名花之里作「明花之里」、主題名作「明風復世」),
 so quotes are corrected against eyeballed burned-in Traditional Chinese subtitles.
 2 venues V081–V082, 12 details D221–D232, both revisits kept as separate venues:
 あつた蓬莱軒 本店 (V081; V073 before) and 名花之里 (V082; V023/V028 before, in
 Kuwana, Mie — NOT Nagoya city; winter illumination season, evening visit).
 Uncertainties: both 蓬莱軒 dish prices NOT mentioned in video (external reference
 ひつまぶし ¥4,950 with source/date noted); red-box grilled eel dish name unconfirmed
 (host never named it — not guessed); 里の湯 NOT visited by host (screenshot is the
 official web page), bathing fee external sources differ (¥1,200 vs ¥1,300); theme-area
 name unclear in narration, verified online as 2025–26 season 「ジパング」; filming
 date not stated (uploaded 2026-02-01, autumn leaves visible). Host verdicts recorded
 honestly: water illumination show 一般, begonia garden skip if extra charge, 華回廊
 strongly recommended. 名花之里 admission ¥2,500–3,000 confirmed from the official
 price page shown in video. Every detail has its own frame (no sharing).
 Frames for video 9 live in video9-GXJAJeDhK7Q/frames/ (V9_new*/D9_new*); eyeballed.
Source video 10: https://youtu.be/KmC_ZPFgGkg
 旅玩家 (ZZ's Travel)《名古屋購物攻略 🛍️｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》2025-12-29, 6:37
 Transcript: NO subtitles at all (manual or auto); faster-whisper (small, language=zh)
 transcript has errors (e.g. 名古屋作「名谷」、三越作「三月」、PARCO作「Paco」、綠洲21作「六州二十一」),
 so quotes are corrected against eyeballed burned-in Traditional Chinese subtitles.
 18 venues V083–V100, 50 details D233–D282. Revisits kept as separate venues:
 名古屋PARCO (V085; V044), 綠洲21 (V087; V040/V074), 久屋大通公園 (V089; V026),
 大須商店街 (V092; V050/V069), 大須觀音 (V093; V051), 近鐵Pass'e (V096; V056),
 三井Outlet (V099; V021/V030/V038), 長島溫泉度假村 (V100; same resort as V029).
 ⚠️ 名鐵百貨店本店 (V094) and 近鐵Pass'e (V096) both CLOSED 2026-02-28 (verified);
 card names marked （已結業）; filmed while still open. V034 名鐵商店 note updated
 with closure impact (note only, other fields untouched).
 Uncertainties: 松坂屋 segment actually shows the 三越 entrance (no Matsuzakaya
 exterior filmed); Pokemon Center is really on 松坂屋本館5F (host narration grouped
 it under PARCO) — corrected and noted; 榮地下街 identified as Sakaechika via the
 tutuanna GRANDE sign vs official floor guide (host never named it); JR高島屋 shop
 locations corrected (HANDS in セントラルタワーズ, due to close 2027-01;
 BIC CAMERA/UNIQLO/GU in JRゲートタワー); 綠洲21 水の宇宙船 closed for renovation
 2026-11-04 to 2027-04-30; Lalaport うんこミュージアム is a permanent facility,
 not an exhibition. Almost no prices mentioned: only MIRAI TOWER ¥1,300 and
 Sky-Boat ¥600, both external references with source/date; everything else 未提及.
 Host mostly listed shop names without entering; tried_by_host marked per actual
 footage (32 of 50 = 否). Every detail has its own frame (no sharing).
 Frames for video 10 live in video10-KmC_ZPFgGkg/frames/ (V10_new*/D10_new*); eyeballed.
Source video 11: https://youtu.be/zpFJhkmfnAY
 Mai Travel Japan 🌸《【2026年12月】愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》2026-11-28, Shorts 0:06
 Transcript: none — the whole Short is one static poster image plus background music,
 no narration and no subtitles. Details come from the poster text and video description,
 cross-checked online against official / Aichi prefecture tourism sources (2026-12-11).
 10 event venues V101–V110, 20 details D283–D302, all 活動 and all time-limited
 Dec 2026–Jan 2027 (some run into Feb/Apr 2027; see each venue's hours/note).
 Only 4 are in Nagoya city (名古屋聖誕市集 V101, ISOGAI花火 V103, 名古屋港冬日燈飾
 V107, 大名古屋聖誕燈飾 V109); the other 6 are elsewhere in Aichi (蒲郡、安城、
 一宮、常滑、清須、東海) — each venue_note says so. 名古屋聖誕市集2026 is at
 久屋大通公園, a revisit location (V026/V089), kept as a separate event card.
 The host did NOT personally attend any event: all 20 details tried_by_host=否.
 Description notes some photos are from past years or are 演出イメージ, so poster
 images may not show the 2026 scene. Prices in the description were checked against
 official sources; prices not in the description are external references with
 source/date noted. 名古屋港燈飾 moved to JETTY廣場 this year (not the old
 つどいの広場); ISOGAI pair/G/展望C seats were sold out per external source and
 there is no free viewing area. Each venue's two details share one poster-photo
 crop frame by design (byte-identical pairs).
 Frames for video 11 live in video11-zpFJhkmfnAY/frames/ (V11_new*/D11_new*); eyeballed.
Source video 12: https://youtu.be/Of77Y5hUjqI
 Nagoya Walking《【名古屋クリスマスマーケット2025】初日の夜に歩いてみた！》2025-12-05, 6:08
 Transcript: NO subtitles at all (manual or auto) and no narration — ambient sound
 plus background music walking video; faster-whisper (small, language=zh) returned
 only the burned-in subtitle credit. All quotes come from eyeballed burned-in
 Japanese/English subtitle screenshots.
 1 event venue V111, 11 details D303–D313. Revisit kept as a separate card:
 名古屋聖誕市集2025 is the same annual event as V101 (2026 edition, from the
 6-second Shorts poster) at 久屋大通公園 (V026/V089). The 2025 edition ran
 2025-12-05 to 12-25 and is over; it is held every December, and all prices /
 contents recorded here are the 2025 ones.
 The host walked both venues (エディオン久屋広場 and エンゼル広場) on the
 opening night in person, but did not eat, drink, ride or join workshops:
 food/experience details are tried_by_host=否, while the tree, Photo Dome,
 dining area and street performance he saw in person are marked 是, exactly
 as in extract.json.
 Uncertainties: Photo Dome and sleigh/Santa photo charges NOT mentioned
 (not guessed as free); hot-chocolate menu lower row (¥700起) and the ¥600
 sausage-menu item names illegible, not guessed; street-performance sign
 lists two time bands (16:30–20:30 / 11:30–20:30) without legible
 weekday/weekend labels; candle workshop ¥3,850起 is an external reference
 (official IG / 東海テレビ, checked 2026-12-11), not stated in video;
 phone 052-954-1195 is external (ウォーカープラス); address 榮3-65 is
 external (asoview), same park as V101's 榮3丁目. Menu prices eyeballed
 on screen: hot chocolate ¥800/¥1,200, sausage ¥1,500, turkey ¥1,000,
 beer ¥1,200–1,300, クリスマスバウンス ¥500.
 Frames for video 12 live in video12-Of77Y5hUjqI/frames/ (V12_new*/D12_new*);
 eyeballed, every detail has its own frame (no sharing).
Source video 13: https://youtu.be/YMK3Y6eZvIs
 to-do chris《8間市區必吃餐廳！巨型拖羅Omakase 🍣 時令限定活毛蟹宴 🦀
 特產松阪牛燒肉 🥩 必吃米芝蓮兩星西餐 🍽️ 昭和特色雞翼居酒屋 🍗
 人氣極上青鰻魚飯 🍱》2026-08-17, 61:35
 User scope: chicken-wing items mandatory (手羽先醬油味／黑炸雞翼／甜酸醬雞錘);
 other places only if per-person spend within HK$500. Of 8 restaurants, 4 kept
 (手羽先むつみ本店 V112, とんかつジョニー V113, タカノフルーツパーラー
 JR名古屋タカシマヤ店 V114, 炭焼うな富士本店 V115), 4 excluded as over
 HK$500 per person (雪月花たなかさとる、Reminiscence、活蟹市、鮨功).
 Conversion uses the video's own price cards ~¥20.3=HK$1 (e.g. ¥1,360=$67hkd),
 so HK$500≈¥10,150; per-venue judgement recorded in each venue_note.
 4 venues V112-V115, 16 details D314-D329. Revisit kept as a separate card:
 炭焼うな富士本店 V115 is the same shop as V006 and V010.
 Transcript: no manual subtitles; auto subtitles hit HTTP 429 repeatedly, so
 faster-whisper (small, language=zh) transcribed the four kept segments
 (00:30-06:50, 34:10-43:20, 55:00-61:35); quotes corrected against eyeballed
 burned-in Traditional Chinese subtitle screenshots. Excluded segments were
 not transcribed; exclusion judged from external menus / Tabelog budgets.
 Uncertainties (kept in venue_note / detail notes, not guessed): user said
 甜酸醬雞錘 but host describes the red ぼんぼん as sweet-spicy (Korean-style),
 recorded as such; 手羽先むつみ hours differ between video description
 (17:00-24:00, old) and Tabelog/HotPepper (15:00 open; Fri/Sat/holiday-eve
 close 1:00 vs 2:00 sources disagree) - Tabelog version used and noted;
 とんかつジョニー opening 11:30 on video card vs 11:00 in description/external;
 金華豚 and 鹿児島黒豚 exact prices not stated in video (金華豚 only
 "百幾蚊港幣"); TAKANO phone unconfirmed, left blank; strawberry parfait
 price/name not stated; 青鰻 bowl exact item name not stated; ひつまぶし
 price not stated. External reference prices carry source + date.
 鮨功 lunch set from ¥10,000 (external) is near the HK$500 line but Tabelog
 budget lunch ¥10,000-14,999 / dinner ¥20,000-29,999, judged over and excluded.
 Frames for video 13 live in video13-YMK3Y6eZvIs/frames/ (V13_new*/D13_new*);
 eyeballed, every venue/detail has its own frame (no sharing).
Source video 14: https://www.instagram.com/reel/DgbisOBxGnn/ (Instagram Reel, NOT YouTube)
  tiffanylhyx (李珝溰 Tiffany)《日本必試 GODIVA朱古力沙冰（FamilyMart期間限定）》
  2026-12-02, 0:17. No subtitle track; Cantonese narration transcribed with
  faster-whisper (small, language=zh), quotes from eyeballed burned-in subtitle
  screenshots + caption text. 1 venue V116 (FamilyMart 全日本, retail), 2 details
  D330-D331. Branch/city in the reel unconfirmed, product sold nationwide, NOT a
  Nagoya exclusive; limited-time/quantity, end date not announced, current stock
  unconfirmed (warnings kept in venue_note). Different chain from V025 7-11, not
  a revisit. Frames in video14-DgbisOBxGnn/frames/ (V14_new0/D14_new0-1); eyeballed.
Source 15 (NON-VIDEO): user text MUJI shopping list 2026-12-14 + official
  MUJI website/Instagram/Threads verification. Original list named Nagoya
  Parco store, closed 2026-05-24; user chose Maruei Galleria replacement.
  1 venue V117 (retail), 10 details D332-D341, tried_by_host=否, no personal
  quantities/age/skin type. video_url = official shop page, chapter blank
  (not a video; videos list stays 14). Frames in source15-muji-maruei/frames/
  (V15_new0/D15_new0-9), official product/store photos, eyeballed; muji.com
  direct downloads 403 so most are CDN-cache copies (see extract.json).
Source 15b (NON-VIDEO): alternative MUJI shops added 2026-12-14 at user
  request. V118 Noritake Shinmachi + V119 Hoshigaoka Mitsukoshi duplicate
  the V117 10 products (D342-D351, D352-D361; detail model cannot share
  items across venues, same product photos). V120 MUJI 500 Esca (small
  ¥500 store) gets only travel bottles/masks + curry/soup (D362-D363),
  no skincare (would mislead). V117 note gains verified-open line +
  alternative shop addresses. Venue frames in source15b-muji-alt/frames/
  (V15b_new0-2), official shop-page photos via CDN cache, eyeballed.
Source 16 (NON-VIDEO): user Dior lipstick list 2026-12-14 + official/
  department-store verification. V121 JR Nagoya Takashimaya 3F (first
  choice), V122 Matsuzakaya Nagoya 1F, V123 Nagoya Sakae Mitsukoshi 1F
  beauty counters; same 4 lipsticks duplicated per counter D364-D375
  (999V ¥6,270, Addict 720 ¥5,940, Addict 524 Diorette ¥5,940 --
  list said 765, corrected to 524 -- Lip Glow 012 ¥4,950), tried=否,
  no personal details. Frames in source16-dior/frames/ (V16_new0-2,
  D16_new0-3), eyeballed; see extract.json for provenance/caveats.
Source video 15: https://youtu.be/8IQTAp88cHM KFunCouple
  Nagoya 6-day itinerary 2024-07-27, 1:42:45. Scope: Nagoya part only;
  Takayama+Shirakawa-go segment (13:18-41:31) excluded per user;
  per-person HK$500 threshold (rate ~JPY20.3=HK$1), no Nagoya venue
  judged over. 21 venues V124-V144, 55 details D376-D430. Revisits as
  new cards: Nagoya Castle V054/V077, Osu V050/V069/V092, Oasis21
  V040/V074/V087, Atsuta Jingu V048/V072, Houraiken V073/V081, Outlet
  V021/V030/V038/V099, Nabana V023/V028/V082, KAKO Hanakuruma V012
  (inferred, not stated). Yabaton Yabacho main store inferred, not stated.
  Branch unconfirmed (address not guessed): Komeda, McDonald's, Isomaru
  Suisan, Tori Sanwa. Gonokami Seisakusho Nagoya branch closed, marked in
  card name. Oasis21 Spaceship-Aqua renovation closure warning kept.
  Frames in video15-8IQTAp88cHM/frames/ renamed V17_new*/D17_new*
  (V15_new* already used by source15 MUJI); eyeballed by extractor.
Source 17 (NON-VIDEO): HARBS city branches added 2026-12-15 at user
  request into PR #21 before merge. V145 Lachic, V146 Nagoya PARCO,
  V147 Matsuzakaya Nagoya 4F (B1 takeout noted), V148 Dai Nagoya
  Building, V149 Takashimaya Gate Tower Mall, V150 JR Tokai Takashimaya
  takeout-only; each duplicates V144's 2 items (D431-D442), tried=否,
  chapter blank, video_url = HARBS official Tokai shop page, frames
  reuse V144's V17_new20/D17_new53/D17_new54. Meitetsu Nagoya branch
  excluded (Meitetsu department store closed 2026-02-28). Hours/phones
  verified 2026-12-15 via Tabelog / Matsuzakaya / PARCO official pages.
Source video 16: https://youtu.be/52TqBJdVEAg Double Xu
  Nagoya Day4: Inuyama Castle + hitsumabushi five ways + night view,
  2024-01-25 (Dec 2023 trip), 15:15. 16 venues V151-V166, 24 details
  D443-D466. Revisits as new cards: Sanko Inari V067, Inuyama Castle
  V068, Inuyama castle town V066. Inuyama Castle current admission
  JPY1,000 noted on new card V153; old card V068 (JPY550) left
  unchanged per user process, parent to flag to user. No venue judged
  over HK$500/person. Frames V18_new*/D18_new* in
  video16-52TqBJdVEAg/frames/ (V16/D16 taken by source16 Dior);
  D450 reuses venue frame V18_new3; eyeballed by extractor.
Source video 17: https://youtu.be/nQWyUkJpKdw Ivan Siu
  Nagoya 55 must-go spots list (EP6), 2024-10-26, 10:53. List-style
  mentions only: NO revisit cards for places already in database;
  only 9 venues without existing cards added (V167-V175, incl. subway
  pass card), 22 details D467-D488. Excluded list summarised in
  README honesty notes (closed Boston Museum, long-closed Nagoya
  City Museum, Legoland, Takayama/Shirakawa-go, ad segment, etc.).
  Warnings kept: Tokugawa Museum closed 2026-12-14 to 2027-01-04;
  Yanagibashi Market closed Sundays; Bakuroichidai dinner courses
  over HK$500 threshold (lunch within); branch inferred, noted.
  Frames V19_new0-8 + D19_extra_* in video17-nQWyUkJpKdw/frames/;
  detail images partly reuse venue frames byte-identical by design.
Source video 18: https://youtu.be/resoAkj99tc PSP Nagoya
  Christmas Market 2026 opening day 12/4 aerial, 2026-12-05, 1:38.
  Revisit new card V176 (same event as V111 2025 edition; V101 is
  2026 poster card), 4 details D489-D492. No narration, no stall
  close-ups/prices in video; period/hours/stall count verified
  against official sources 2026-12-21. Frames V21_new0/D21_new0-3
  in video18-resoAkj99tc/frames/.
Hidden column (2026-12-11): Venues and Details each carry a trailing `hidden`
  column ("是" = hidden by default, "" = shown). Venues read it via
  v.get("hidden","") so older entries default to shown; Details support an
  optional 13th tuple element (same pattern as tried_by_host, 12th). The
  website combines the Excel default with per-browser localStorage overrides.
"""
import json, shutil
from pathlib import Path
from urllib.parse import quote
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

WORK = Path.home() / "workspace/travel-go-where-work"
REPO = Path.home() / "workspace/travel-go-where"
VIDEO_URL = "https://youtu.be/TXcEgVk4Hto"
VIDEO_TITLE = "名古屋9間美食新選擇！早餐吃紅豆、關東煮加紅味噌｜鰻魚飯三吃・味噌豬排・手羽先・台灣拉麵｜日本旅遊・名古屋自由行・吉田社長 Japan TV"
CHANNEL = "吉田社長 Japan TV（樂吃購！日本 Chii & Yui）"

VIDEO2_URL = "https://youtu.be/IZIaltcpvUw"
VIDEO2_TITLE = "[名古屋 🇯🇵 English Sub] 2026 爆食地圖：實測 9 間名店！炭燒鰻魚飯 MVP 🏆 海水級鹹度味噌烏冬 ❌｜誠實避雷清單"
CHANNEL2 = "Maison CF・澳洲老華僑CF"

VIDEO3_URL = "https://youtu.be/c5BG1kABIXU"
VIDEO3_TITLE = "連日本人都瘋狂的超美燈海名花之里！全日本最大的OUTLET好逛？日本COCO壱番屋居然有熱壓吐司？名古屋車站走路4分鐘住宿分享！｜雙人徐✌️"
CHANNEL3 = "Double Xu"
VIDEO3_PUBLISHED = "2024-01-11"
VIDEO3_DURATION = "17:37"

VIDEO4_URL = "https://youtu.be/_41VYoJwoGE"
VIDEO4_TITLE = "EP1 - 名花之里 長島溫泉 一日遊 ‧ 名花之里值得去？‧湯浴之島開箱 ‧ 超好逛長島Outlet‧ 名古屋必食早餐 Cafe ‧ 當地人推介吞拿魚居酒屋"
CHANNEL4 = "Marco Sir"
VIDEO4_PUBLISHED = "2024-05-30"
VIDEO4_DURATION = "20:22"

VIDEO5_URL = "https://youtu.be/lBW2-g8X1Tw"
VIDEO5_TITLE = "名古屋榮商圈購物地圖｜2026名古屋最新開幕百貨、只能逛一間就選這裡！"
CHANNEL5 = "醉旅宿 Merry Journey"
VIDEO5_PUBLISHED = "2026-08-20"
VIDEO5_DURATION = "15:47"

VIDEO6_URL = "https://youtu.be/Mi8o6COkGAU"
VIDEO6_TITLE = "名古屋自由行 Vlog｜名古屋推薦酒店。名古屋必去景點。名古屋必吃美食。名古屋必買特產｜名古屋旅遊購物攻略｜Nagoya Japan Travel Vlog"
CHANNEL6 = "旅玩家 (ZZ's Travel)"
VIDEO6_PUBLISHED = "2025-12-22"
VIDEO6_DURATION = "35:03"

VIDEO7_URL = "https://youtu.be/GDO78xs1nTE"
VIDEO7_TITLE = "超划算! 還未過度旅遊的日本太好玩啦~【日本中部: 名古屋&三重】一家大小Happy又刺激的5日4夜行程攻略&路線"
CHANNEL7 = "風信子與旦那"
VIDEO7_PUBLISHED = "2026-07-20"
VIDEO7_DURATION = "40:47"

VIDEO8_URL = "https://youtu.be/gC8cN8Weqzk"
VIDEO8_TITLE = "【名古屋ひとり旅】名古屋のグルメと観光を楽しむ1泊2日🏯｜美味しいグルメを堪能｜ぴよりんvillage🐥｜コンパル｜あつた蓬莱軒｜熱田神宮｜名古屋城【Nagoya Vlog】"
CHANNEL8 = "Yuitabi"
VIDEO8_PUBLISHED = "2026-08-19"
VIDEO8_DURATION = "26:01"

VIDEO9_URL = "https://youtu.be/GXJAJeDhK7Q"
VIDEO9_TITLE = "【日本走走】人生必看！「名花之里」日本最大燈光秀 & 必吃鰻魚飯 #なばなの里"
CHANNEL9 = "叔叔出行了"
VIDEO9_PUBLISHED = "2026-02-01"
VIDEO9_DURATION = "8:15"

VIDEO10_URL = "https://youtu.be/KmC_ZPFgGkg"
VIDEO10_TITLE = "名古屋購物攻略 🛍️｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略"
CHANNEL10 = "旅玩家 (ZZ's Travel)"
VIDEO10_PUBLISHED = "2025-12-29"
VIDEO10_DURATION = "6:37"

VIDEO11_URL = "https://youtu.be/zpFJhkmfnAY"
VIDEO11_TITLE = "【2026年12月】愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！"
CHANNEL11 = "Mai Travel Japan 🌸"
VIDEO11_PUBLISHED = "2026-11-28"
VIDEO11_DURATION = "0:06"

VIDEO12_URL = "https://youtu.be/Of77Y5hUjqI"
VIDEO12_TITLE = "【名古屋クリスマスマーケット2025】初日の夜に歩いてみた！"
CHANNEL12 = "Nagoya Walking"
VIDEO12_PUBLISHED = "2025-12-05"
VIDEO12_DURATION = "6:08"

VIDEO13_URL = "https://youtu.be/YMK3Y6eZvIs"
VIDEO13_TITLE = "8間市區必吃餐廳！巨型拖羅Omakase 🍣 時令限定活毛蟹宴 🦀 特產松阪牛燒肉 🥩 必吃米芝蓮兩星西餐 🍽️ 昭和特色雞翼居酒屋 🍗 人氣極上青鰻魚飯 🍱"
CHANNEL13 = "to-do chris"
VIDEO13_PUBLISHED = "2026-08-17"
VIDEO13_DURATION = "61:35"

VIDEO14_URL = "https://www.instagram.com/reel/DgbisOBxGnn/"
VIDEO14_TITLE = "日本必試 GODIVA朱古力沙冰（FamilyMart期間限定）"
CHANNEL14 = "@tiffanylhyx（李珝溰 Tiffany）"
VIDEO14_PUBLISHED = "2026-12-02"
VIDEO14_DURATION = "0:17"

VIDEO15_URL = "https://youtu.be/8IQTAp88cHM"
VIDEO15_TITLE = "【2024名古屋6日5夜自由行】行程懶人包｜必去景點｜必食名物"
CHANNEL15 = "KFunCouple"
VIDEO15_PUBLISHED = "2024-07-27"
VIDEO15_DURATION = "1:42:45"

VIDEO16_URL = "https://youtu.be/52TqBJdVEAg"
VIDEO16_TITLE = '【日本名古屋自由行Day4】犬山城好玩嗎？32種串物吃到飽？爆排一小時的鰻魚飯五吃超讚！牛舌串必吃！整個蘋果的糖葫蘆？日本人排爆的小倉紅豆吐司好吃？名古屋NO.1的百萬半露天夜景超美！'
CHANNEL16 = "雙人徐 Double Xu"
VIDEO16_PUBLISHED = "2024-01-25"
VIDEO16_DURATION = "15:15"

VIDEO17_URL = "https://youtu.be/nQWyUkJpKdw"
VIDEO17_TITLE = '名古屋極限懶人包🤩｜玩轉55個必去景點 🚇｜超簡單自由行攻略 📍｜玩盡人氣打卡點✨｜【名古屋自由行 EP6】'
CHANNEL17 = "Ivan Siu 蕭文諾"
VIDEO17_PUBLISHED = "2024-10-26"
VIDEO17_DURATION = "10:53"

VIDEO18_URL = "https://youtu.be/resoAkj99tc"
VIDEO18_TITLE = '名古屋クリスマスマーケット2026\u3000初日12/4'
CHANNEL18 = "PSP"
VIDEO18_PUBLISHED = "2026-12-05"
VIDEO18_DURATION = "1:38"

# Source 15: non-video (user list + official MUJI verification)
SOURCE15_SHOP_URL = "https://www.muji.com/jp/ja/shop/detail/046710"

VENUES = [
 dict(venue_id="V001", main_category="食店", name_ja="BUCYO COFFEE", name_zh="部長咖啡", category="喫茶店・早餐",
  area="名古屋站", address="愛知縣名古屋市中村區名駅南1-10-9 山善ビル1F",
  access="JR名古屋站步行約10分鐘", hours="07:15–17:00（早餐最後點餐10:30）", closed="無休",
  phone="", price_range="約¥850–¥1,100/人", chapter_start="01:26", chapter_end="05:39",
  note="Tabelog高分名店，片中排隊30–40分鐘。名古屋早餐文化代表：點咖啡送吐司演變而來。門口貼有「香味過濃的香水／柔軟精請留意」告示。片中拼作BUCHO，店名官方拼法為BUCYO。",
  source="影片字幕 + Trip.com／artefice.cafe食評核實地址及營業時間"),
 dict(venue_id="V002", main_category="食店", name_ja="島正（しましょう）", name_zh="島正", category="味噌關東煮・居酒屋",
  area="伏見／榮", address="愛知縣名古屋市中區榮2-1-19",
  access="地下鐵東山線伏見站步行約3–4分鐘", hours="17:00–22:00", closed="星期六、日及公眾假期",
  phone="052-231-5977", price_range="約¥1,000–¥3,000/人", chapter_start="05:39", chapter_end="08:27",
  note="1949年（昭和24年）創業老字號，前身為路邊攤「きむらや」。不能訂位，片中建議17:00開門前到場排隊。招牌是八丁味噌煮成的「どて焼き」（味噌關東煮）。",
  source="影片字幕 + tabemaro／Life Designs核實地址、營業時間及創業年份"),
 dict(venue_id="V003", main_category="食店", name_ja="マックスバリュ太閤店", name_zh="MaxValu太閤店", category="超市・手信",
  area="名古屋站", address="愛知縣名古屋市中村區太閤1-19-42",
  access="名古屋站步行約5分鐘", hours="24小時營業", closed="不定休",
  phone="052-459-3880", price_range="手信零食為主，片中未提價錢", chapter_start="08:27", chapter_end="11:05",
  note="Aeon旗下大型超市，24小時營業，適合搭夜班機抵達後先採購零食及酒。片中主持為東京同事挑選伴手禮，非堂食食店。",
  source="影片字幕 + MaxValu東海官網／NAVITIME核實地址及24小時營業"),
 dict(venue_id="V004", main_category="食店", name_ja="わんこ手羽と親鳥のお店 かちてば", name_zh="かちてば（手羽先專賣店）", category="手羽先・居酒屋",
  area="榮", address="愛知縣名古屋市中區錦3-17-5 EXIT NISHIKI（榮のれん街內）",
  access="地下鐵榮站1號出口步行約1分鐘，摩天輪對面", hours="星期一至四 16:00–翌01:00；星期五 16:00–翌03:00；星期六 15:00–翌03:00；星期日及假期 15:00–翌01:00", closed="無休",
  phone="052-265-5668", price_range="約¥2,000–¥2,999/人", chapter_start="12:08", chapter_end="16:24",
  note="位於約70米長的昭和風「榮のれん街」內。店內有二樓秘密基地式座位。片中稱是主持的私藏好店。",
  source="影片字幕 + HotPepper／Tabelog核實地址及營業時間"),
 dict(venue_id="V005", main_category="食店", name_ja="カツレツMATSUMURA", name_zh="MATSUMURA炸豬排", category="炸豬排・法式",
  area="名古屋站", address="愛知縣名古屋市中村區名駅3-28-12 大名古屋ビルヂング3F",
  access="名古屋站直結，大名古屋ビルヂング3樓，步行約5分鐘", hours="午餐 11:00–15:00（L.O. 14:00）；晚餐 17:00–22:00（L.O. 21:00）", closed="依大名古屋ビルヂング休館日",
  phone="", price_range="DUO定食¥3,080", chapter_start="16:24", chapter_end="19:10",
  note="片中字幕寫作MATSUMARU，實店名為MATSUMURA。Tabelog豬排百名店，法式低溫調理，全店僅約10席，建議經TableCheck／Tabelog預約。上菜採逐道式，非傳統鐵網＋無限高麗菜。",
  source="影片字幕 + 2026年6月／9月食記核實店名、地址、營業時間及DUO定食價錢"),
 dict(venue_id="V006", main_category="食店", name_ja="炭焼うな富士", name_zh="炭燒鰻富士", category="鰻魚飯",
  area="鶴舞／名古屋站（分店未確認）", address="本店：愛知縣名古屋市昭和區白金1-1-4 プレザント白金1F；名駅店：愛知縣名古屋市中村區名駅4-8-18 名古屋三井ビルディング北館B1",
  access="本店近鶴舞站；名駅店近名古屋站", hours="未核實（片中未提及）", closed="未核實",
  phone="052-881-0067（本店）", price_range="上鰻魚飯三吃約¥5,640起（本店，2026年10月食記）", chapter_start="19:10", chapter_end="23:46",
  note="片中未講明去的是哪間分店，Excel以最有名的本店為主記錄，並同時列出名駅店地址，出發前請確認。米芝蓮Bib Gourmand、Tabelog鰻魚百名店。用330g特大青鰻，1,000度以上炭火燒製。",
  source="影片字幕 + 2026年10月食記核實本店地址及價錢；分店未確認，已註明"),
 dict(venue_id="V007", main_category="食店", name_ja="お馬のおやこ", name_zh="お馬のおやこ", category="居酒屋・馬肉",
  area="大須", address="愛知縣名古屋市中區大須2-11-5",
  access="地下鐵鶴舞線大須觀音站步行約2分鐘", hours="17:00–翌03:00", closed="每月第一個星期一（官方網站稱年中無休，資料有出入，出發前請電話確認）",
  phone="052-221-1308", price_range="約¥2,000–¥2,999/人", chapter_start="23:46", chapter_end="27:29",
  note="大須商店街內的隱藏深夜居酒屋，外觀昏暗、內裡座無虛席。菜單逾150種，每道菜旁標明功效（如對高血壓、肝、腦活性、體寒有效）。1990年（平成2年）創業。",
  source="影片字幕 + Tabelog／Retty核實地址、營業時間及電話"),
 dict(venue_id="V008", main_category="食店", name_ja="台湾ラーメン 江楽 名駅店", name_zh="台灣拉麵 江樂 名駅店", category="拉麵",
  area="名古屋站／龜島", address="愛知縣名古屋市西區名駅2-17-13",
  access="JR名古屋站步行約15分鐘；地下鐵龜島站步行約5分鐘", hours="星期二至日 11:00–14:50、18:00–翌00:00", closed="星期一",
  phone="052-526-6551", price_range="台灣拉麵¥890（片中餐牌）", chapter_start="28:25", chapter_end="30:23",
  note="片中餐牌截圖寫明「台湾ラーメン 江楽 名駅店」，地址名駅2-17-13，確認為名駅店而非瑞穗本店。YouTube上近期頗紅，Tabelog及Google評分高。",
  source="影片餐牌截圖 + Tabelog核實地址、營業時間及電話"),
 dict(venue_id="V009", main_category="食店", name_ja="Shisha Cafe Lounge Neom", name_zh="Neom（地球咖啡廳）", category="夜咖啡・水煙酒吧",
  area="榮", address="愛知縣名古屋市中區榮4-2-8 シエルブルー栄広小路10F",
  access="榮站附近（12號出口附近）", hours="星期一至五 14:00–翌05:00；星期六、日 11:30–翌05:00（料理L.O. 翌04:00）", closed="未核實",
  phone="", price_range="季節水果布拉塔芝士¥1,800；其他未提及", chapter_start="30:23", chapter_end="33:01",
  note="榮站大樓10樓，電梯一開即見懸掛的巨型地球／月球投影。晚上可抽水煙及飲酒，下午有下午茶拼盤，深夜亦可點芭菲。熱門時段用餐限時2小時，可加價延長。適合夜貓、約會及二攤。",
  source="影片字幕 + HotPepper核實地址、營業時間及布拉塔芝士價錢"),
 dict(venue_id="V010", main_category="食店", name_ja="炭焼うな富士", name_zh="炭燒鰻富士", category="鰻魚飯",
  area="鶴舞／名古屋站（本店）", address="本店：愛知縣名古屋市昭和區白金1-1-4 プレザント白金1F；名駅店：愛知縣名古屋市中村區名駅4-8-18 名古屋三井ビルディング北館B1",
  access="本店近鶴舞站；名駅店近名古屋站", hours="未核實（片中未提及）", closed="未核實",
  phone="052-881-0067（本店）", price_range="全餐連啤酒約¥10,000（片中口述）；上鰻魚飯三吃約¥5,640起（本店，2026年10月食記）", chapter_start="01:08", chapter_end="03:59",
  video_url=VIDEO2_URL,
  note="與上一條片 V006 為同一間店，本片再訪並列為 MVP。Tabelog 3.78、全日本第25、名古屋第1；1995年開業；無預約等約30分鐘，店方提供暖帳篷及暖手包。用330g特大青鰻，1,000度以上炭火燒製。主持評分 4.5/5。",
  source="影片字幕 + 2026年10月食記核實本店地址及價錢；分店未確認，已註明"),
 dict(venue_id="V011", main_category="食店", name_ja="cafe MARU", name_zh="cafe MARU（溝紋布甸咖啡店）", category="咖啡・布甸",
  area="円頓寺／國際中心", address="愛知縣名古屋市西區那古野2-19-23 ZERO-NEXT 1F",
  access="地下鐵櫻通線國際中心站14號出口步行約7分鐘", hours="11:00–18:00；星期五、六及假日前夕 11:00–18:00、19:00–23:00（夜間變身小酒吧）", closed="不定休",
  phone="090-6089-8111", price_range="布甸＋飲品套餐¥1,200（片中口述）", chapter_start="03:59", chapter_end="06:14",
  video_url=VIDEO2_URL,
  note="2023年開業，Tabelog 3.44，僅14席，灰白簡約裝修；旅系 influencer Maru 開設，職員英文流利。片中簡介地址寫那古野2-19-2，與 Tabelog／多個食評核實的 2-19-23 有出入，以核實地址為準。主持評分 4/5。",
  source="影片字幕 + Tabelog／nagoya-meshi 核實地址、營業時間及電話"),
 dict(venue_id="V012", main_category="食店", name_ja="コーヒーハウス カコ 花車本店", name_zh="Coffee House KAKO 花車本店", category="喫茶店・早餐",
  area="名古屋站／花車", address="愛知縣名古屋市中村區名駅5-16-17 花車ビル南館1F",
  access="地下鐵國際中心站步行約2分鐘", hours="平日 7:00–19:00（L.O. 18:30）；土日祝 7:00–17:00（L.O. 16:30）；早餐 7:00–11:00", closed="無休",
  phone="052-586-0239", price_range="咖啡＋¥550升級多士套餐（片中口述）", chapter_start="06:14", chapter_end="07:37",
  video_url=VIDEO2_URL,
  note="1972年創業老牌喫茶店，Tabelog 3.72；保留開業時的吊燈、掛鐘及彩繪玻璃，點咖啡送基本多士早餐。主持評分 4/5，常排隊。",
  source="影片字幕 + Noritake／macaroni 核實地址、營業時間及電話"),
 dict(venue_id="V013", main_category="食店", name_ja="恵亭 タワーズプラザ名古屋店", name_zh="惠亭（味噌豬排）", category="味噌豬排",
  area="名古屋站", address="愛知縣名古屋市中村區名駅1-1-4 JRセントラルタワーズ（タワーズプラザ）13F",
  access="JR名古屋站直結", hours="未核實（片中未提及）", closed="未核實",
  phone="", price_range="約¥1,000–¥2,000/人（外部參考）", chapter_start="07:37", chapter_end="08:46",
  video_url=VIDEO2_URL,
  note="和幸（Wako）旗下品牌，Tabelog 3.41；味噌醬另上、可自行控制份量，飯／味噌湯／椰菜絲可續。主持評分 4/5，但嫌食到一半偏膩，認為豬排配傳統微酸豬排醬更開胃。",
  source="影片字幕 + restaurantguru／食評核實地址及價錢範圍；營業時間未核實"),
 dict(venue_id="V014", main_category="食店", name_ja="まるや本店 中部国際空港店", name_zh="丸屋本店 中部國際機場店", category="鰻魚飯",
  area="中部國際機場", address="愛知縣常滑市セントレア1-1 中部國際空港セントレア4F レンガ通り",
  access="名鐵空港線中部國際機場站步行約3分鐘", hours="10:00–21:30（L.O. 21:00）", closed="無休",
  phone="0569-38-0803", price_range="上鰻魚丼¥5,800（片中餐牌）", chapter_start="08:46", chapter_end="10:23",
  video_url=VIDEO2_URL,
  note="機場分店，市內其他分店 Tabelog 3.62；上鰻魚丼九件厚切鰻魚、木盒上菜；炭香較鰻富士稍淡。主持評分 4/5，稱上機前食到鰻魚大餐係真正幸福。",
  source="影片餐牌截圖 + tabiiro／Tabelog 核實地址、營業時間及上鰻魚丼價錢"),
 dict(venue_id="V015", main_category="食店", name_ja="鳥開総本家 栄ラシック店", name_zh="鳥開總本家 榮Lachic店", category="名古屋土雞・手羽先",
  area="榮", address="愛知縣名古屋市中區榮3-6-1 ラシック7F",
  access="地下鐵榮站16號出口步行約1分鐘", hours="平日 11:00–15:30（L.O. 15:00）、17:00–22:00（L.O. 21:00）；土日祝 11:00–22:00（L.O. 21:00）", closed="年末年始除外年中無休（依設施）",
  phone="052-259-6101", price_range="約¥2,000/人起（官方預算目安2,000円台〜）", chapter_start="10:23", chapter_end="12:07",
  video_url=VIDEO2_URL,
  note="片頭字幕地址為榮ラシック店（與影片簡介寫名駅1-1-4有出入，以片中分店及官方網站為準）。名古屋コーチン專門店；手羽先唐揚げ為炸非烤，唐揚げグランプリ最高金賞；親子丼全國丼グランプリ9度金賞（主持未點）。主持評分 3.5/5。",
  source="影片片頭字幕 + 官方網站／Tabelog 核實地址、營業時間及電話"),
 dict(venue_id="V016", main_category="食店", name_ja="地魚食堂 てるてる", name_zh="地魚食堂 Teruteru", category="海鮮丼・海鮮料理",
  area="柳橋中央市場／名古屋站", address="愛知縣名古屋市中村區名駅4-15-2 マルナカ食品センター（柳橋中央市場內）",
  access="JR名古屋站步行約10分鐘", hours="午市 11:00–14:30、晚市 17:00–22:00（Retty 另載 11:00–14:00／17:30–22:00，出發前請確認）", closed="年中無休",
  phone="052-551-0251", price_range="特上海鮮丼約¥2,000（外部食評參考）", chapter_start="12:07", chapter_end="13:20",
  video_url=VIDEO2_URL,
  note="片中字幕音譯「Teuo Shokudo Teruteru」，實店名「地魚食堂てるてる」（舊名 Sea Dining TERU TERU）。主持失望之選 1，評分 3.5/5：刺身味道淡、大拖羅有筋；主持稱與福岡柳橋聯合市場食過的海鮮丼差好遠。",
  source="影片字幕 + Retty／Yahoo! 專家文章核實地址、營業時間及電話；營業時間兩個來源有出入，已註明"),
 dict(venue_id="V017", main_category="食店", name_ja="矢場とん（Outlet美食街分店）", name_zh="矢場とん（Outlet美食街分店）", category="味噌豬排",
  area="未確認（Outlet美食街）", address="本店：愛知縣名古屋市中區大須3-6-18（主持去的是Outlet美食街分店，分店未確認）",
  access="未核實", hours="未核實（分店未確認）", closed="未核實",
  phone="", price_range="約¥1,000–¥2,000/人（外部參考）", chapter_start="13:20", chapter_end="14:30",
  video_url=VIDEO2_URL,
  note="主持在逛 Outlet 時於美食街分店用餐，分店未確認（名古屋近郊候選：三井 Outlet Park Jazz Dream 長島、岡崎）；影片簡介只列本店地址。味噌醬預先淋滿全塊豬排，食到一半醬汁完全滲入炸皮、變得極鹹，主持食了一半食唔晒；主持稱「一次就夠」，評分 3.5/5。【2026-12-11更新：第六條片（旅玩家 ZZ's Travel《名古屋自由行 Vlog》，Mi8o6COkGAU）確認分店為三井Outlet Park 爵士之夢長島美食廣場店（長島Outlet店），分店已確認。】",
  source="影片字幕 + 影片簡介（本店地址）；分店未確認，已註明"),
 dict(venue_id="V018", main_category="食店", name_ja="山本屋総本家 JR名古屋駅店", name_zh="山本屋總本家 JR名古屋站店", category="味噌煮込烏冬",
  area="名古屋站", address="愛知縣名古屋市中村區名駅1-1-4 名古屋うまいもん通り広小路口（JR名古屋駅構內）",
  access="JR名古屋站構內", hours="11:00–22:00（L.O. 21:30）", closed="不定（依設施）",
  phone="", price_range="未提及（一般味噌煮込烏冬約¥1,320–¥1,430，外部參考）", chapter_start="14:30", chapter_end="16:08",
  video_url=VIDEO2_URL,
  note="片中稱「山本屋總本家」，但 JR 名古屋駅店在部分資料列為「山本屋本店」系統（1907年創業），總本家（1925年創業）分店在 JR 中央塔 13F，兩家店名相近易混淆，出發前請確認。大名味噌煮込烏冬為 JR 名古屋駅店限定，配炸蝦＋名古屋土雞。主持評分 3/5，湯底過鹹。",
  source="影片字幕 + じゃらん／JR Central 核實地址及營業時間；店名系統出入已註明"),
 # --- video 3 (c5BG1kABIXU, Double Xu) ---
 dict(venue_id="V019", main_category="酒店", name_ja="相鉄フレッサイン 名古屋駅桜通口", name_zh="相鐵FRESA INN 名古屋站櫻通口", category="商務酒店",
  area="名古屋站", address="愛知縣名古屋市中村區名駅4-4-15",
  access="JR名古屋站櫻通口步行約4分鐘", hours="Check-in 15:00／Check-out 11:00", closed="未核實",
  phone="", price_range="主持稱4晚、每晚約2,000出（未講明貨幣，疑為台幣）；網上雙人房約¥9,000–¥13,000/晚起", chapter_start="00:23", chapter_end="02:58",
  video_url=VIDEO3_URL,
  note="250間房。機器自助check-in，介面有中文，職員會從旁協助。1樓有免費借用（離子夾、加濕器）及備品區；2樓有販賣機、投幣洗衣、微波爐、製冰機。樓下有便利商店。房間偏細，雙人床兩個人瞓有啲迫，但乾淨、無異味。",
  source="影片字幕（zh-TW）＋ JTB／駅探核實地址、交通及房價"),
 dict(venue_id="V020", main_category="食店", name_ja="カレーハウスCoCo壱番屋 名駅サンロード店", name_zh="CoCo壱番屋 名駅地下街店", category="咖哩飯・早餐",
  area="名古屋站", address="愛知縣名古屋市中村區名駅4-7-25 名古屋地下街Sun Road內",
  access="JR／地下鐵名古屋站直結（Sun Road地下街）", hours="08:00–21:30（早餐8:00–10:30；營業時間各來源有出入，出發前請確認）", closed="無休",
  phone="052-587-3530", price_range="約¥1,000/人以內；早餐套餐¥671–¥858", chapter_start="02:58", chapter_end="06:07",
  video_url=VIDEO3_URL,
  note="名古屋發祥咖哩連鎖。呢間分店限定早餐「ココ・デ・モーニング」，用隔籬CoCo壱Bakery嘅香料麵包（咖喱味食パン／香料牛角包）；早餐唔可以用平板點，要同店員講。Tabelog 3.5。主持話日本壹番屋咖哩比台灣更重口味、偏鹹口。",
  source="影片字幕（zh-TW）＋ Tabelog／Retty／食記核實地址、營業時間、電話及早餐價錢"),
 dict(venue_id="V021", main_category="零售", name_ja="三井アウトレットパーク ジャズドリーム長島", name_zh="三井Outlet Park 爵士之夢長島", category="Outlet商場",
  area="長島／桑名市", address="三重縣桑名市長島町浦安368",
  access="近鐵桑名站轉三重交通巴士往長島溫泉約20分鐘，終點落車即到；名古屋站有名鐵巴士直行約50分鐘", hours="商舖10:00–20:00；美食廣場平日11:00–21:00、土日祝10:30–21:00", closed="不定休",
  phone="0594-45-8700", price_range="入場免費；主持逛咗5小時", chapter_start="07:35", chapter_end="11:08",
  video_url=VIDEO3_URL,
  note="日本最大級Outlet之一，約300間店。主持話品牌齊全、折扣唔錯，值得逛。1–2樓有美食區。片中提到前一集介紹過嘅矢場豬排咖哩呢度都有（未試）。注意：Outlet位於三重縣桑名市，唔係名古屋市內。",
  source="影片字幕（zh-TW）＋ Wikipedia／觀光三重核實地址、電話及營業時間"),
 dict(venue_id="V022", main_category="食店", name_ja="日本橋 天丼 金子半之助 三井アウトレットパークジャズドリーム長島店", name_zh="金子半之助 爵士之夢長島店", category="天丼",
  area="長島／桑名市（爵士之夢長島2F美食廣場）", address="三重縣桑名市長島町浦安368 Parkside Area 2F",
  access="爵士之夢長島2樓美食廣場內", hours="未核實（美食廣場平日11:00–21:00、土日祝10:30–21:00）", closed="未核實",
  phone="0594-41-2725", price_range="約¥1,000–¥1,999/人（Tabelog）", chapter_start="08:50", chapter_end="10:33",
  video_url=VIDEO3_URL,
  note="東京有名天丼老店，呢間係美食廣場分店。片中稱價錢比台灣分店平唔少。味噌湯另售。主持口中嘅「鰻魚」實為穴子（星鰻）。",
  source="影片字幕（zh-TW）＋ Tabelog／Retty核實地址、電話及價錢"),
 dict(venue_id="V023", main_category="景點", name_ja="なばなの里", name_zh="名花之里", category="燈海・花卉主題樂園",
  area="長島／桑名市", address="三重縣桑名市長島町駒江漆畑270",
  access="近鐵長島站轉三重交通巴士往名花之里；名古屋出發可買近鐵套票", hours="10:00–21:00（土日祝至22:00，視時期而定）；燈飾約17:00起", closed="不定休",
  phone="0594-41-0787", price_range="入場料約¥2,300–¥2,500（連¥1,000金券，視時期而定）", chapter_start="11:08", chapter_end="16:33",
  video_url=VIDEO3_URL,
  note="日本最大級燈海之一，一年四季有唔同花卉。2023年度冬季主題係世界遺產三座大金字塔。入口有寄物櫃，唔夠百元零錢可去入口換錢。主持話新北耶誕城完全無法比。注意：名花之里位於三重縣桑名市，唔係名古屋市內。",
  source="影片字幕（zh-TW）＋ 觀光／食記核實地址、營業時間、入場費及展望台價錢"),
 dict(venue_id="V024", main_category="酒店", name_ja="ホテル京阪名古屋", name_zh="名古屋京阪酒店", category="酒店",
  area="錦", address="愛知縣名古屋市中區錦3-2-1",
  access="地下鐵丸の内站／久屋大通站步行約3–4分鐘", hours="入住15:00／退房11:00", closed="",
  phone="052-954-0321", price_range="港幣$900一晚（3人房，片中字幕）", chapter_start="00:11", chapter_end="01:28",
  video_url=VIDEO4_URL,
  note="三人房三張單人床，乾淨、浴室比一般日本酒店大，性價比高；片中字幕一晚港幣$900（每人$300）。酒店有259間房。",
  source="影片＋官方網站核實（2026-12-11）"),
 dict(venue_id="V025", main_category="零售", name_ja="セブン-イレブン", name_zh="7-11便利店", category="便利店",
  area="名古屋市", address="未提及（片中未講邊間分店）",
  access="", hours="24小時（一般）", closed="",
  phone="", price_range="未提及", chapter_start="01:28", chapter_end="02:29",
  video_url=VIDEO4_URL,
  note="水果沙冰（急凍水果＋思慕雪機），主持最推士多啤梨菠蘿香蕉＋乳酪，每日飲一至兩杯。片中未提價錢。",
  source="影片；價錢參考セブン-イレブン官方（2026年思慕雪約¥298–420含稅）"),
 dict(venue_id="V026", main_category="景點", name_ja="久屋大通公園", name_zh="久屋大通公園", category="公園",
  area="久屋大通／榮", address="愛知縣名古屋市中區丸の内3丁目／錦3丁目一帶",
  access="地下鐵久屋大通站即達", hours="24小時開放（公園免費）", closed="",
  phone="", price_range="免費（公園）；外賣另計", chapter_start="02:29", chapter_end="03:26",
  video_url=VIDEO4_URL,
  note="主持在久屋大通站地下街買外賣返酒店食；公園本身片中未多作介紹。",
  source="影片＋官方資料核實（2026-12-11）"),
 dict(venue_id="V027", main_category="食店", name_ja="ダイヤコーヒー", name_zh="dia coffee", category="喫茶店・早餐",
  area="東櫻／久屋大通", address="愛知縣名古屋市東區東櫻1-6-11",
  access="地下鐵久屋大通站附近（片中由酒店步行前往）", hours="星期一至四 6:00–17:00（Google資料；另有舊食評稱6:00–20:00，未完全核實）", closed="星期五至日（Google資料；舊食評稱星期日及假期休，未完全核實）",
  phone="052-951-7821", price_range="咖啡早餐套餐¥600", chapter_start="03:26", chapter_end="06:04",
  video_url=VIDEO4_URL,
  note="自家烘焙咖啡機（門口見咖啡渣）、Google評分4.0–4.3分；小倉紅豆厚多士大推。",
  source="影片＋Google／Tabelog核實（2026-12-11，營業時間來源有出入）"),
 dict(venue_id="V028", main_category="景點", name_ja="なばなの里", name_zh="名花之里", category="花卉公園",
  area="長島", address="三重縣桑名市長島町駒江漆畑270",
  access="名鐵巴士總站直達巴士（套票）", hours="10:00–21:00（按季節有變）", closed="",
  phone="0594-41-0787", price_range="入村料¥2,500/人（片中2024年4月價，含¥1,000消費券）", chapter_start="06:04", chapter_end="11:04",
  video_url=VIDEO4_URL,
  note="主持整體失望：花比想像中少，粉蝶花田唔震撼，溫室只係一片綠色；「一次就夠」。拍攝時為4月非燈飾期。與 V023 為同一間店，呢條片再訪（4 月非燈飾期）；今次主持整體失望，評價同 V023（冬季燈海）唔同。",
  source="影片＋官方網站核實（2026-12-11；2026-10-17起燈飾期票價¥2,500–3,200）"),
 dict(venue_id="V029", main_category="活動", name_ja="長島温泉 湯あみの島", name_zh="長島溫泉 湯浴之島", category="溫泉",
  area="長島", address="三重縣桑名市長島町浦安333",
  access="名花之里乘巴士前往（套票回程經溫泉）", hours="9:30–21:00（週末及假期至23:00），入浴10:00起", closed="",
  phone="0594-45-1111", price_range="大人¥2,500；15:00後¥1,600（片中口述，2024年價）", chapter_start="11:04", chapter_end="12:31",
  video_url=VIDEO4_URL,
  note="主持非常推介；17個戶外風呂、室內瀑布風呂、電力按摩池、3樓大食堂；溫泉內不能拍攝，片中用長島Resort官方頻道影片介紹。",
  source="影片＋官方網站核實（2026-12-11；現時15:00後票價為¥1,900，與片中2024年價¥1,600有出入）"),
 dict(venue_id="V030", main_category="零售", name_ja="三井アウトレットパーク ジャズドリーム長島", name_zh="三井OUTLET PARK 爵士之夢長島", category="Outlet",
  area="長島", address="〒511-1135 三重縣桑名市長島町浦安368",
  access="長島溫泉旁，Outlet門口買巴士套票直達返名古屋站", hours="店舖10:00–20:00", closed="",
  phone="0594-45-8700", price_range="免費入場", chapter_start="12:31", chapter_end="13:03",
  video_url=VIDEO4_URL,
  note="約300間店，Coach、Burberry、Nike、SHIPS、Urban Research、United Arrows等；主持掛住血拼，拍得少。與 V021 為同一間店，呢條片再訪。",
  source="影片＋官方網站核實（2026-12-11）"),
 dict(venue_id="V031", main_category="食店", name_ja="大衆酒場 ミチシルベ", name_zh="大衆酒場ミチシルベ", category="居酒屋",
  area="名古屋站／榮", address="愛知縣名古屋市中區榮3-3-1 マルエイガレリア 3F（片中稱名古屋站Wing、Maruei Galeria 3樓；分店未完全確認）",
  access="名古屋站附近（片中由名古屋站步行）", hours="平日17:00–23:00，週六日16:00–23:00", closed="",
  phone="052-211-7553", price_range="未提及", chapter_start="13:03", chapter_end="20:22",
  video_url=VIDEO4_URL,
  note="以新鮮藍鰭吞拿魚刺身聞名，日本人推介、評分3.x分；DIY玉子燒¥420。另有一間「大人の大衆酒場ミチシルベ」在榮3-9-1，片中分店未確認。",
  source="影片＋Tabelog／Google核實（2026-12-11）"),
 # --- video 5 (lBW2-g8X1Tw, 醉旅宿 Merry Journey; 只提取兩間 Chikawa 店) ---
 dict(venue_id="V032", main_category="零售", name_ja="ちいかわらんど 名古屋パルコ店", name_zh="吉伊卡哇樂園 名古屋PARCO店", category="IP專賣店",
  area="榮", address="愛知県名古屋市中区栄3-29-1 名古屋パルコ 東館3階",
  access="地下鐵名城線矢場町站直結（南改札→PARCO連絡通路入東館B1F，再上3階）；榮站步行約7分鐘", hours="10:00–20:00", closed="不定休",
  phone="052-684-7870（個人網誌 kappanlife-blog 2026年10月資訊，未經官方核實）", price_range="免費入場（商品另計）", chapter_start="11:44", chapter_end="12:57",
  video_url=VIDEO5_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E3%81%A1%E3%81%84%E3%81%8B%E3%82%8F%E3%82%89%E3%82%93%E3%81%A9+%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%91%E3%83%AB%E3%82%B3%E5%BA%97",
  note="2022年12月3日開業；2025年4月25日由東館B1F搬到東館3階Kiddy Land樓層內。入場免費，繁忙日子可能要整理券／事先入場申請，行前請查官方。片中系列（人魚島草裙／樂園／寶寶）係2026年7月拍攝時嘅款式，款式會定期換。營業時間有資料出入：Chiikawa Land本身列10:00–20:00，Kiddy Land樓層新聞稿列10:00–21:00，以PARCO營業時間為準，行前請再確認。",
  source="醉旅宿 Merry Journey《名古屋榮商圈購物地圖》(2026-08-20)＋網上核實：Tabigraph ちいかわらんど全店一覽、nankabenri 店舖一覽、Kiddy Land新聞稿（2025-04-25移設）、kappanlife-blog（2026-10資訊），2026-12-11查"),
 dict(venue_id="V033", main_category="食店", name_ja="ちいかわ焼き 名古屋パルコ店", name_zh="吉伊卡哇鯛魚燒 名古屋PARCO店", category="鯛魚燒",
  area="榮", address="愛知県名古屋市中区栄3-29-1 名古屋PARCO 西館B1F",
  access="地下鐵名城線矢場町站直結（4號出口方面→西館B1F）；榮站步行約7分鐘", hours="10:00–20:00", closed="不定休",
  phone="未提及（Tabelog標示不明）", price_range="每個350円（含稅）", chapter_start="13:00", chapter_end="13:58",
  video_url=VIDEO5_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E3%81%A1%E3%81%84%E3%81%8B%E3%82%8F%E7%84%BC%E3%81%8D+%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%91%E3%83%AB%E3%82%B3%E5%BA%97",
  note="2026年3月17日開業，常設店（唔係期間限定），東海地區首間常設店。平日多數可以直接買，假日／公眾假期要事先預約（前一日10:00起先到先得，片中主持亦提醒「假日就要先抽整理券才能入場」，規則或會變，行前請查官方）。每人每次購買數量有限（2026年10月資訊指每人每次限買2個）。除6款常規口味外有週替わり限定口味，片中ラッコ係檸檬味（2026年7月拍攝時）；冬季限定口味由2026年11月27日起推出。現場製作，亦賣鯛魚燒系列周邊。",
  source="醉旅宿 Merry Journey《名古屋榮商圈購物地圖》(2026-08-20)＋網上核實：Tabelog ちいかわ焼き 名古屋パルコ店（2026/03更新）、ちいかわ焼き官方新聞稿（朝日新聞轉載，2026-11-27）、kappanlife-blog（2026-10資訊），2026-12-11查"),
 # --- video 6 (Mi8o6COkGAU, 旅玩家 ZZ's Travel) ---
 dict(venue_id="V034", main_category="零售", name_ja="名鉄商店", name_zh="名鐵商店", category="手信店",
  area="名古屋站", address="愛知県名古屋市中村区名駅1-2-4 名鉄百貨店本店メンズ館1F",
  access="JR名古屋站／名鐵名古屋站步行約2分鐘", hours="10:00–20:00", closed="無休",
  phone="052-414-6301", price_range="手信約 ¥2,240–3,240（片中價牌）", chapter_start="01:10", chapter_end="01:30",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E9%89%84%E5%95%86%E5%BA%97%20%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="名古屋站附近嘅手信精選店，適合旅客買手信。注意：名鐵百貨店本店將於2026年2月末閉店（71年歷史，閉店清貨至2026-12-31）；片中拍攝時仍營業，2026年12月行程已無法前往。更新核實（2026-12-11）：名鐵百貨店本店已於2026-02-28結業，位於メンズ館1F嘅名鐵商店亦隨之結業，現時已去唔到。",
  source="影片燒錄字幕（親眼對照截圖）＋ co-trip／ecbo／中日新聞核實地址、電話及營業時間（2026-12-11）"),
 dict(venue_id="V035", main_category="酒店", name_ja="ザ ロイヤルパークホテル アイコニック 名古屋", name_zh="The Royal Park Hotel Iconic 名古屋", category="酒店",
  area="榮", address="愛知県名古屋市中区栄4-1-1 中日ビル24F",
  access="地下鐵東山線／名城線榮站地下直通（7:00–23:00）", hours="Check-in 15:00／Check-out 11:00", closed="無休",
  phone="052-269-1118", price_range="未提及（房價未提及）", chapter_start="02:00", chapter_end="02:50",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E3%82%B6%20%E3%83%AD%E3%82%A4%E3%83%A4%E3%83%AB%E3%83%91%E3%83%BC%E3%82%AF%E3%83%9B%E3%83%86%E3%83%AB%20%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%8B%E3%83%83%E3%82%AF%20%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="2024年開業，246間房，全部客房25樓以上；住客專用桑拿＋展望浴、健身室、餐廳／酒廊／酒吧。",
  source="影片燒錄字幕（親眼對照截圖）＋ JAL／NAVITIME／travel.co.jp 核實地址、電話及設施（2026-12-11）"),
 dict(venue_id="V036", main_category="食店", name_ja="炭焼きうなぎ・かしわ 登河 栄店", name_zh="炭燒鰻魚・柏 登河 榮店", category="鰻魚飯",
  area="榮", address="愛知県名古屋市中区栄3-28-119",
  access="地下鐵東山線／名城線榮站步行約5分鐘", hours="星期一／二／四／五 11:00–14:30（L.O. 14:00）、17:30–22:00（L.O. 21:30）；星期六／日／假期 11:00–15:00、17:30–22:00", closed="星期三",
  phone="052-684-9310", price_range="¥4,000–6,000/人（Tabelog外部參考）", chapter_start="02:50", chapter_end="04:20",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E7%82%AD%E7%84%BC%E3%81%8D%E3%81%86%E3%81%AA%E3%81%8E%E3%83%BB%E3%81%8B%E3%81%97%E3%82%8F%20%E7%99%BB%E6%B2%B3%20%E6%A0%84%E5%BA%97",
  note="NAVITIME 另列第1／第3個星期二休業，與上述星期三休業有出入，出發前請確認。",
  source="影片燒錄字幕（親眼對照截圖）＋ Tabelog／NAVITIME 核實地址、電話及營業時間（2026-12-11）"),
 dict(venue_id="V037", main_category="食店", name_ja="ベーカリー&レストラン 沢村 名古屋", name_zh="沢村麵包及餐廳 名古屋店", category="麵包店・咖啡",
  area="名古屋站", address="愛知県名古屋市中村区名駅4-7-1 ミッドランドスクエアB1F",
  access="JR名古屋站櫻通口步行約5分鐘；地下鐵名古屋站直結", hours="7:30–21:00（早餐 7:30–11:00）", closed="未核實",
  phone="052-589-2477", price_range="未提及", chapter_start="05:00", chapter_end="06:20",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E3%83%99%E3%83%BC%E3%82%AB%E3%83%AA%E3%83%BC%26%E3%83%AC%E3%82%B9%E3%83%88%E3%83%A9%E3%83%B3%20%E6%B2%A2%E6%9D%91%20%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="營業時間有出入：官方網站列閉店 22:00，Tabelog 列 21:00。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站／Tabelog 核實地址、電話及營業時間（2026-12-11）"),
 dict(venue_id="V038", main_category="零售", name_ja="三井アウトレットパーク ジャズドリーム長島", name_zh="三井Outlet Park 爵士之夢長島", category="Outlet商場",
  area="長島／桑名市", address="三重県桑名市長島町浦安368",
  access="名古屋站有名鐵巴士直行約50分鐘；近鐵桑名站轉三重交通巴士往長島溫泉約20分鐘，終點落車即到", hours="商舖 10:00–20:00；美食廣場平日 11:00–21:00、土日祝 10:30–21:00", closed="不定休",
  phone="0594-45-8700", price_range="入場免費", chapter_start="06:50", chapter_end="09:30",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E4%BA%95%E3%82%A2%E3%82%A6%E3%83%88%E3%83%AC%E3%83%83%E3%83%88%E3%83%91%E3%83%BC%E3%82%AF%20%E3%82%B8%E3%83%A3%E3%82%BA%E3%83%89%E3%83%AA%E3%83%BC%E3%83%A0%E9%95%B7%E5%B3%B6",
  note="再訪：V021（video 3）及 V030（video 4）已收錄同一商場，本次另立新卡並註明再訪。Outlet 位於三重縣桑名市，唔係名古屋市內。主持平日去，唔擠擁。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站核實地址、電話及營業時間（2026-12-11）；再訪參照 V021／V030"),
 dict(venue_id="V039", main_category="食店", name_ja="天婦羅きしめん たもん 中日ビル店", name_zh="天婦羅扁烏冬 Tamon 中日大樓店", category="烏冬",
  area="榮", address="愛知県名古屋市中区栄4-1-1 中日ビルB1F 栄めし小路",
  access="地下鐵東山線／名城線榮站直通（中日ビルB1F）", hours="11:00–21:00", closed="未核實",
  phone="", price_range="約 ¥1,000（外部參考）", chapter_start="08:40", chapter_end="09:30",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%A4%A9%E5%A9%A6%E7%BE%85%E3%81%8D%E3%81%97%E3%82%81%E3%82%93%20%E3%81%9F%E3%82%82%E3%82%93%20%E4%B8%AD%E6%97%A5%E3%83%93%E3%83%AB%E5%BA%97",
  note="唔係 Outlet 美食廣場：片中 08:40–08:50 畫面證實係中日ビルB1F 栄めし小路（榮美食街）；主持話「逛完Outlet之後，我回到酒店樓下的美食街」。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／Tabelog 核實地址及營業時間（2026-12-11）"),
 dict(venue_id="V040", main_category="景點", name_ja="オアシス21", name_zh="綠洲21", category="展望台・地標",
  area="榮", address="愛知県名古屋市東区東桜1-11-1",
  access="地下鐵東山線／名城線榮站步行約3分鐘", hours="水の宇宙船 10:00–21:00；銀河の広場 6:00–23:00；iCenter 10:00–20:00", closed="無休（水の宇宙船 2026-11-04 至 2027-04-30 閉館維修）",
  phone="", price_range="入場免費", chapter_start="10:00", chapter_end="12:30",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E3%82%AA%E3%82%A2%E3%82%B7%E3%82%B921%20%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="重要：水の宇宙船（玻璃屋頂）2026-11-04 至 2027-04-30 閉館維修，Field of Green／銀河の広場部分區域閉館至2027年7月；片中拍攝時屋頂仍開放，2026年12月去會見到閉館。MIRAI TOWER（名古屋電視塔）喺隔籬。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站核實地址及營業時間、維修閉館資料（2026-12-11）"),
 dict(venue_id="V041", main_category="食店", name_ja="カフェ ヴィゴーレ 名古屋オアシス21店", name_zh="Caffe VIGORE 名古屋綠洲21店", category="咖啡",
  area="榮", address="愛知県名古屋市東区東桜1-11-1 オアシス21 B1F",
  access="地下鐵東山線／名城線榮站步行約3分鐘（Oasis 21 B1F）", hours="星期一至五 7:00–22:00；星期六／日／假期 7:30–22:00", closed="未核實",
  phone="052-957-2006", price_range="未提及（morning set 參考 ¥580）", chapter_start="11:00", chapter_end="11:30",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E3%82%AB%E3%83%95%E3%82%A7%20%E3%83%B4%E3%82%A3%E3%82%B4%E3%83%BC%E3%83%AC%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%82%AA%E3%82%A2%E3%82%B7%E3%82%B921%E5%BA%97",
  note="主持喺度食早餐，獨立成店（唔係 Oasis 21 嘅細項），跟返以往「主持食過嘅店獨立成 venue」做法。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／Tabelog 核實地址、電話及營業時間（2026-12-11）"),
 dict(venue_id="V042", main_category="景點", name_ja="愛知県美術館", name_zh="愛知縣美術館", category="美術館",
  area="榮", address="愛知県名古屋市東区東桜1-13-2 愛知芸術文化センター10F",
  access="地下鐵東山線／名城線榮站步行約3分鐘（愛知芸術文化センター10F）", hours="10:00–18:00（星期五至 20:00，閉館前30分鐘停止入場）", closed="星期一（假期順延）、12/28–1/3",
  phone="052-971-5511", price_range="收藏展 ¥500（成人）", chapter_start="13:00", chapter_end="14:00",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%9C%8C%E7%BE%8E%E8%A1%93%E9%A4%A8",
  note="落雨日都值得去；10F大堂有隱藏觀景位望 Oasis 21／MIRAI TOWER。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站核實地址、電話、營業時間及票價（2026-12-11）"),
 dict(venue_id="V043", main_category="食店", name_ja="鈴波本店", name_zh="鈴波本店", category="燒魚定食",
  area="榮", address="愛知県名古屋市中区栄3-7-23",
  access="地下鐵名城線矢場町站步行約3分鐘", hours="膳処 11:00–14:30（L.O.）；売店 10:00–18:00", closed="無休（元旦除外）",
  phone="052-261-1300", price_range="未提及（參考：定食 ¥1,650–2,600）", chapter_start="14:20", chapter_end="15:00",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E9%88%B4%E6%B3%A2%E6%9C%AC%E5%BA%97%20%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="主持話「到店的全是當地人」。魚乾專門店，膳処食燒魚定食，売店買魚乾手信。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站／mapple 核實地址、電話、營業時間及參考價（2026-12-11）"),
 dict(venue_id="V044", main_category="零售", name_ja="名古屋パルコ", name_zh="名古屋PARCO", category="百貨商場",
  area="榮", address="愛知県名古屋市中区栄3-29-1",
  access="地下鐵名城線矢場町站直結（東館B1F）", hours="10:00–21:00", closed="不定休（南館 2027-02-28 閉館）",
  phone="", price_range="免費入場；店內消費另計", chapter_start="15:00", chapter_end="17:30",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%91%E3%83%AB%E3%82%B3",
  note="營業時間不同來源有出入：japan-atlas（2026-06 核實）列 10:00–21:00，triptojapan 列 10:00–20:00。東館、西館、南館、midi 館組成，連絡通路樓層複雜。跟 V021 Outlet 做法，成個商場做一個零售 venue，入面嘅店做細項。",
  source="影片燒錄字幕（親眼對照截圖）＋ japan-atlas／triptojapan 核實地址及營業時間（2026-12-11）"),
 dict(venue_id="V045", main_category="零售", name_ja="ALPEN NAGOYA", name_zh="ALPEN 名古屋", category="運動用品",
  area="榮", address="愛知県名古屋市中区栄3-18-1 ナディアパーク B1F–5F",
  access="地下鐵名城線矢場町站步行約2分鐘", hours="10:30–20:00", closed="不定休",
  phone="", price_range="免費入場；商品另計", chapter_start="17:50", chapter_end="18:00",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=ALPEN%20NAGOYA",
  note="2024-03-29 開業，日本最大級旗艦店（約30萬件商品；B1 高爾夫、1–3F Sports Depo、4–5F Alpen Outdoors、室內跑道）。唔係 PARCO 入面，係獨立 venue。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／新聞核實地址、營業時間及開業資料（2026-12-11）"),
 dict(venue_id="V046", main_category="食店", name_ja="世界の山ちゃん 名古屋駅東店", name_zh="世界山將 名古屋站東店", category="雞翼",
  area="名古屋站", address="愛知県名古屋市中村区名駅4-16-27",
  access="JR名古屋站櫻通口步行約5分鐘", hours="星期一至六 17:00–24:15（L.O. 23:30）；星期日／假期 17:00–23:15（L.O. 22:30）", closed="無休",
  phone="052-561-2871", price_range="約 ¥660–1,000/人", chapter_start="18:00", chapter_end="19:00",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E4%B8%96%E7%95%8C%E3%81%AE%E5%B1%B1%E3%81%A1%E3%82%83%E3%82%93%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E9%A7%85%E6%9D%B1%E5%BA%97",
  note="分店已確認：名古屋駅東店（片中地址牌）。星期六開店時間有出入：HotPepper 列 16:00，官方列 17:00。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／HotPepper 核實地址、電話及營業時間（2026-12-11）"),
 dict(venue_id="V047", main_category="食店", name_ja="ブルーボトルコーヒー 名古屋栄カフェ", name_zh="Blue Bottle Coffee 名古屋榮店", category="咖啡",
  area="榮", address="愛知県名古屋市中区栄4-1-1 中日ビル1F",
  access="地下鐵東山線／名城線榮站直通（中日ビル1F）", hours="8:00–20:00", closed="未核實",
  phone="", price_range="未提及", chapter_start="19:40", chapter_end="20:00",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E3%83%96%E3%83%AB%E3%83%BC%E3%83%9C%E3%83%88%E3%83%AB%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E6%A0%84%E3%82%AB%E3%83%95%E3%82%A7",
  note="2024-04-23 開業，中部第一間；67席；就喺 Royal Park Hotel 樓下（同一幢中日ビル）。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／新聞核實地址、營業時間及開業資料（2026-12-11）"),
 dict(venue_id="V048", main_category="景點", name_ja="熱田神宮", name_zh="熱田神宮", category="神社",
  area="熱田", address="愛知県名古屋市熱田区神宮1-1-1",
  access="名鐵神宮前站步行約3分鐘；JR熱田站步行約8分鐘；地下鐵名城線熱田神宮西站步行約7分鐘", hours="境內24小時開放；宝物館 9:00–16:30（最後入場 16:10）；授与所 7:00–日落", closed="宝物館每月最後一個星期三及翌日、12/25–12/31休館",
  phone="", price_range="免費參拜；宝物館 ¥500", chapter_start="20:00", chapter_end="21:30",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E7%86%B1%E7%94%B0%E7%A5%9E%E5%AE%AE",
  note="名古屋最重要神社，供奉草薙神劍；片中係夏天去，參道有屋台，晚上會好熱鬧。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站核實地址、營業時間及票價（2026-12-11）"),
 dict(venue_id="V049", main_category="景點", name_ja="白鳥庭園", name_zh="白鳥庭園", category="庭園",
  area="熱田", address="愛知県名古屋市熱田区熱田西町2-5",
  access="地下鐵名城線熱田神宮西站步行約10分鐘", hours="9:00–17:00（入場至 16:30）", closed="星期一、12/29–1/3",
  phone="", price_range="¥300（成人）", chapter_start="22:00", chapter_end="23:20",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E7%99%BD%E9%B3%A5%E5%BA%AD%E5%9C%92%20%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="園內茶寮汐入 9:30–16:30（L.O. 16:00），和菓子セット ¥750、抹茶ぜんざい ¥900。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站核實地址、營業時間及票價（2026-12-11）"),
 dict(venue_id="V050", main_category="景點", name_ja="大須商店街", name_zh="大須商店街", category="商店街",
  area="大須", address="愛知県名古屋市中区大須",
  access="地下鐵鶴舞線／名城線大須観音站步行約2分鐘", hours="核心時間 11:00–19:00（各店不同；不少店星期三休）", closed="各店不同",
  phone="", price_range="免費；小食約 ¥300–1,100", chapter_start="23:30", chapter_end="27:10",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%A0%88%E5%95%86%E5%BA%97%E8%A1%97%20%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="約1,200間店、約1.7km，招財貓拱門地標；跟新範圍規則納入（商店街唔好因為太普通就 ignore）。街內嘅店做細項。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／觀光資料核實概況（2026-12-11）"),
 dict(venue_id="V051", main_category="景點", name_ja="大須観音", name_zh="大須觀音", category="寺廟",
  area="大須", address="愛知県名古屋市中区大須2-21-47",
  access="地下鐵鶴舞線／名城線大須観音站步行約2分鐘", hours="本堂 6:00–19:00；境內24小時", closed="無休",
  phone="", price_range="免費", chapter_start="25:20", chapter_end="25:40",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%A0%88%E8%A6%B3%E9%9F%B3",
  note="每月18日及28日有市集。跟新範圍規則納入（寺廟唔好因為太普通就 ignore）。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／觀光資料核實地址及開放時間（2026-12-11）"),
 dict(venue_id="V052", main_category="食店", name_ja="名古屋大酒場だるま", name_zh="名古屋大酒場 Daruma", category="居酒屋",
  area="錦／榮", address="愛知県名古屋市中区錦3-18-18",
  access="地下鐵東山線／名城線榮站1號出口步行約1分鐘", hours="星期一至四 16:00–24:00、星期五 16:00–24:00、星期六 11:00–24:00、星期日及假期 11:00–24:00（食物 L.O. 23:00）", closed="無休（官方）",
  phone="052-973-2088", price_range="約 ¥620–1,680（關東煮，官方餐牌）", chapter_start="26:40", chapter_end="27:00",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%A4%A7%E9%85%92%E5%A0%B4%E3%81%A0%E3%82%8B%E3%81%BE",
  note="唔係大須：喺錦（榮站1號出口附近，步行1分鐘），2008年開業，4層約200席。營業時間有出入：官方至 24:00，Tabelog／HotPepper 列至 03:00／04:00，以官方為準。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站核實地址、電話、營業時間及餐牌價錢（2026-12-11）"),
 dict(venue_id="V053", main_category="活動", name_ja="東別院 暮らしの朝市", name_zh="東別院生活早市", category="朝市",
  area="橘／中區", address="愛知県名古屋市中区橘2-8-55 真宗大谷派名古屋別院境内",
  access="地下鐵名城線東別院站步行約3分鐘", hours="每月8日／18日／28日 10:00–14:00（7–9月夜市 17:00–21:00）", closed="只在8／18／28日舉行",
  phone="", price_range="免費入場；攤檔另計", chapter_start="27:20", chapter_end="29:10",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E5%88%A5%E9%99%A2%20%E6%9A%AE%E3%82%89%E3%81%97%E3%81%AE%E6%9C%9D%E5%B8%82",
  note="片中叫「生活早市」，官方名係 暮らしの朝市。不同日期攤檔陣容不同（8日有機、18日年輕／個人、28日老店）。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站核實地址、日期及時間（2026-12-11）"),
 dict(venue_id="V054", main_category="景點", name_ja="名古屋城", name_zh="名古屋城", category="城堡",
  area="名古屋城", address="愛知県名古屋市中区本丸1-1",
  access="地下鐵名城線名古屋城站步行約5分鐘", hours="9:00–16:30（城門17:00關；本丸御殿入場至16:00）", closed="12/29–1/1",
  phone="", price_range="¥1,000（成人，2026-10-01起）", chapter_start="29:20", chapter_end="31:40",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%9F%8E",
  note="門票 2026-10-01 起由 ¥500 加至 ¥1,000（成人），中學生以下免費，名古屋市65歲以上 ¥300。天守自2018年起閉館，只可外觀；木造重建目標2030年代初。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方網站核實地址、營業時間及票價（2026-12-11）"),
 dict(venue_id="V055", main_category="食店", name_ja="vegetable cafe & seafood bar saien", name_zh="saien 蔬菜咖啡及海鮮酒吧", category="咖啡・海鮮",
  area="名古屋城", address="愛知県名古屋市中区二の丸1-2 金シャチ横丁宗春ゾーン",
  access="地下鐵名城線名古屋城站步行約5分鐘（金シャチ橫丁宗春ゾーン）", hours="10:30–22:30（星期日到 20:00）", closed="未核實",
  phone="052-212-8553", price_range="午餐約 ¥1,500（Gurunavi外部參考）", chapter_start="31:50", chapter_end="32:00",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=vegetable%20cafe%20saien%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%9F%8E",
  note="地址有出入：片中字幕寫二の丸1-3，官方寫二の丸1-2，以官方為準。營業時間不同來源有出入（10:30–21:00／22:00）。招牌：金シャチ橫丁ソフト ¥980（金箔雪糕）、ソフトシェルクラブバーガー ¥980，片中未見主持食。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／Gurunavi 核實地址、電話及營業時間（2026-12-11）"),
 dict(venue_id="V056", main_category="零售", name_ja="近鉄パッセ", name_zh="近鐵Passe", category="百貨商場",
  area="名古屋站", address="愛知県名古屋市中村区名駅1-2-2",
  access="近鐵名古屋站直結；JR名古屋站步行約2分鐘", hours="B1F 10:00–20:30；1–7F 10:00–20:00；8–9F 10:00–21:00", closed="1月1日",
  phone="", price_range="免費入場；店內消費另計", chapter_start="32:00", chapter_end="32:50",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E8%BF%91%E9%89%84%E3%83%91%E3%83%83%E3%82%BB%20%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="B1F 係食品層（御座候喺 B1F，另立地點）；1–7F 女裝為主，8F 書店，9F Tower Records。",
  source="影片燒錄字幕（親眼對照截圖）＋ walkerplus／iko-yo 核實地址及營業時間（2026-12-11）"),
 dict(venue_id="V057", main_category="食店", name_ja="山本屋総本家 JR名古屋駅店", name_zh="山本屋總本家 JR名古屋站店", category="味噌煮込烏冬",
  area="名古屋站", address="愛知県名古屋市中村区名駅1-1-4 名古屋うまいもん通り広小路口（JR名古屋駅構內）",
  access="JR名古屋站構內（名古屋うまいもん通り）", hours="11:00–22:00（L.O. 21:30）", closed="不定（依設施）",
  phone="", price_range="¥1,470–2,460（片中落單機）", chapter_start="33:00", chapter_end="33:40",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%B1%B1%E6%9C%AC%E5%B1%8B%E7%B7%8F%E6%9C%AC%E5%AE%B6%20JR%E5%90%8D%E5%8F%A4%E5%B1%8B%E9%A7%85%E5%BA%97",
  note="再訪：V018（video 2）已收錄同一分店，本次另立新卡並註明再訪。店名系統出入見 V018（JR 名古屋駅店在部分資料列為「山本屋本店」系統，總本家分店在 JR 中央塔 13F，兩家店名相近易混淆）。V018 主持評分 3/5、湯底過鹹；本片主持話烏冬「看起來有點煮過頭了？」。",
  source="影片燒錄字幕（親眼對照截圖）＋ V018 資料；落單機價錢片中親眼核實（2026-12-11）"),
 dict(venue_id="V058", main_category="食店", name_ja="御座候 近鉄パッセ店", name_zh="御座候 近鐵Passe店", category="大判燒",
  area="名古屋站", address="愛知県名古屋市中村区名駅1-2-2 近鉄パッセ B1F",
  access="近鐵名古屋站直結（近鐵パッセB1F）", hours="09:00–20:30", closed="無休（元日除外）",
  phone="052-583-1138", price_range="每隻約 ¥110（5個 ¥550）", chapter_start="33:50", chapter_end="34:00",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E5%BE%A1%E5%BA%A7%E5%80%99%20%E8%BF%91%E9%89%84%E3%83%91%E3%83%83%E3%82%BB%E5%BA%97",
  note="Tabelog 登記名「御座候 近鉄東海店」；一則 Tabelog 頁面列為「掲載保留」（營運狀況未確認），出發前請確認。姬路發祥回轉燒，赤あん／白あん兩款。",
  source="影片燒錄字幕（親眼對照截圖）＋ Tabelog／ヒトサラ核實地址、電話及營業時間（2026-12-11）；價錢片中價牌親眼核實"),
 dict(venue_id="V059", main_category="酒店", name_ja="イビススタイルズ名古屋", name_zh="宜必思尚品名古屋酒店", category="酒店",
  area="名古屋站", address="愛知県名古屋市中村区名駅4-22-24",
  access="JR名古屋站櫻通口步行約8分鐘；宮都地下街4番出口約2分鐘", hours="Check-in 14:00／Check-out 11:00", closed="無休",
  phone="052-571-0571", price_range="未提及（房價未提及）", chapter_start="34:20", chapter_end="34:30",
  video_url=VIDEO6_URL,
  google_maps_url="https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%83%93%E3%82%B9%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AB%E3%82%BA%E5%90%8D%E5%8F%A4%E5%B1%8B",
  note="全房禁煙；check-in 前／check-out 後免費寄存行李；停車場 14 個位 ¥2,500/晚。",
  source="影片燒錄字幕（親眼對照截圖）＋ 官方／NAVITIME 核實地址、電話及設施（2026-12-11）"),
 # --- video 7 (GDO78xs1nTE, 風信子與旦那) ---
 dict(venue_id='V060', main_category='景點', name_ja='常滑やきもの散歩道', name_zh='常滑陶藝散步道', category='散步道・陶藝',
  area='常滑', address='愛知縣常滑市榮町3-8（常滑市陶磁器會館，散步道起點）',
  access='名鐵常滑線常滑站步行約5分鐘；中部國際機場搭名鐵約3分鐘到常滑站', hours='全日開放（戶外散步道）', closed='無休',
  phone='0569-34-8888（常滑觀光協會／陶磁器會館）', price_range='免費', chapter_start='01:00', chapter_end='02:00',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%B8%B8%E6%BB%91%E5%B8%82%E6%A0%84%E7%94%BA3-8',
  note='包括招き貓通り（39尊陶製招き貓＋11尊寫實貓像）、巨大見守り貓とこにゃん（高3.8m、闊6.3m，頭部＋左前足，背面係平的）、土管坂、明治時期登窯（東榮窯）；A路線約1.6km（約1小時）、B路線約4km（約2.5小時）；主持話玩2–3小時差唔多。',
  source='影片字幕 + Aichi Now／常滑觀光協會核實地址、路線、とこにゃん尺寸'),
 dict(venue_id='V061', main_category='食店', name_ja='パン工房 風舎 常滑店', name_zh='麵包工房風舍 常滑店', category='麵包店',
  area='常滑', address='愛知縣常滑市榮町3-90',
  access='名鐵常滑線常滑站東出口步行約8分鐘', hours='11:00–17:00（Tabelog 2026/04更新話11:00–16:00，來源有出入，見備註）', closed='星期二休（祝日除外；2025年7–8月火・水休）',
  phone='0569-34-8833', price_range='未提及（Tabelog 預算 ~¥999/人）', chapter_start='02:00', chapter_end='02:24',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%B8%B8%E6%BB%91%E5%B8%82%E6%A0%84%E7%94%BA3-90',
  note='古民家麵包店，喺やきもの散歩道沿途；完全無添加＋天然酵母；對面有常滑牛奶攤位；營業時間來源有出入：Tabelog（2026/04更新）寫11:00–16:00，Jalan／MATCHA／Gurunavi寫11:00–17:00。',
  source='影片字幕 + Tabelog／Jalan／MATCHA核實地址、營業時間、電話'),
 dict(venue_id='V062', main_category='酒店', name_ja='THE STRINGS HOTEL NAGOYA', name_zh='The Strings Hotel 名古屋', category='設計酒店・婚禮酒店',
  area='名古屋站／笹島', address='愛知縣名古屋市中村區平池町4-60-7',
  access='JR／地下鐵名古屋站櫻通口步行約10分鐘；青波線笹島Live站步行約3分鐘', hours='Check-in 15:00（至翌日02:00）／Check-out 11:00', closed='無休',
  phone='052-589-0577', price_range='約¥12,000–19,000/晚（片中畫面文字；主持口述約¥10,000–20,000）', chapter_start='02:24', chapter_end='06:19',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8D%80%E5%B9%B3%E6%B1%A0%E7%94%BA4-60-7',
  note="教堂參考紐約 St. Patrick's Cathedral 設計，喺城市中心營造世外桃源氣氛；LEGOLAND官方合作夥伴酒店（生日計劃包LEGOLAND小童門票——留意：LEGOLAND本身按用戶要求不提取，呢度只係酒店計劃內容）；Gramercy Suite／New York Lounge 2026-06-01至06-20裝修（Ikyu）。早餐喺2F Chef's Live Kitchen，7:00–10:00（L.O. 9:30），單買約¥4,000/人（NEWT）。",
  source='影片字幕 + 官方／JTB／Ikyu核實地址、check-in/out、早餐'),
 dict(venue_id='V063', main_category='零售', name_ja='HAERA', name_zh='HAERA（ハエラ）', category='百貨商場',
  area='榮', address='愛知縣名古屋市中區錦3-25-1 ザ・ランドマーク名古屋栄 B2F–4F',
  access='地下鐵東山線／名城線榮站直結', hours='物販 10:00–20:00；飲食 11:00–最大23:00（各店不同；名店 11:00–19:00）', closed='不定休（12/31全館18:00閉店、1/1–1/2休館）',
  phone='', price_range='免費入場', chapter_start='06:19', chapter_end='07:19',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E9%8C%A63-25-1',
  note='2026-06-11開業，榮最高超高層「ザ・ランドマーク名古屋栄」B2F–4F，全65店（東海初出店40店、新業態16店）；「榮える」＋「Era」造字；5–9F係TOHOシネマズ名古屋榮（10銀幕、1,655席，同日開業），上層係Conrad名古屋；拍攝時未開張，主持只係外觀介紹，未入內；片中話約60多間店（實際65間）。',
  source='影片字幕 + HAERA官方FAQ／tabemaro核實開業日、地址、營業時間、店數'),
 dict(venue_id='V064', main_category='食店', name_ja='コーヒーハウス カコ 柳橋店', name_zh='Coffee House KAKO 柳橋店', category='喫茶店・早餐',
  area='名古屋站／柳橋', address='愛知縣名古屋市中村區名駅5-30-4 名駅KD大廈1F',
  access='地下鐵國際中心站步行約2–5分鐘；JR名古屋站步行約5分鐘', hours='7:00–17:00（L.O. 16:30）；早餐 7:00–11:00', closed='星期四休（官方IG 2026-11；NAVITIME舊資料話無休，見備註）',
  phone='052-583-8839', price_range='咖啡¥650起；多士套餐升級 +¥550', chapter_start='07:19', chapter_end='07:48',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8D%80%E5%90%8D%E9%A7%855-30-4',
  note='片中無講明分店名；按外觀（白色瓷磚外牆、門口排隊）及行程路線判斷為柳橋店，但花車本店（已在 V012）裝修風格相似（吊燈、彩繪玻璃），未能100%排除；如證實係花車本店，呢張卡應刪除。1972年創業；招牌多士＋自製果醬＋紅豆蓉；主持話要早啲嚟排隊。營業時間來源有出入：官方IG（2026-11）7:00–17:00星期四休；NAVITIME舊資料7:00–18:00無休。',
  source='影片字幕 + 官方IG／NAVITIME核實地址、營業時間、電話'),
 dict(venue_id='V065', main_category='食店', name_ja='まるや本店 名駅3丁目店', name_zh='丸屋本店 名駅3丁目店', category='鰻魚飯',
  area='名古屋站', address='愛知縣名古屋市中村區名駅3-18-19 GEMS名駅三丁目5F',
  access='地下鐵名古屋站步行約3分鐘（地下街Unimall 10號出口向北3分鐘）', hours='11:00–23:00（L.O. 22:00）', closed='無休',
  phone='', price_range='上ひつまぶし¥5,250；塩だれひつまぶし¥5,800', chapter_start='07:48', chapter_end='11:00',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8D%80%E5%90%8D%E9%A7%853-18-19',
  note='分店確認方法：片中餐牌價錢（上ひつまぶし¥5,250、塩だれ¥5,800）同名駅3丁目店平板點餐畫面完全一致（2026-08-30食客相片）；天白本店上ひつまぶし¥4,850，價錢唔啱。呢間唔係V014中部國際機場店，係唔同分店。鰻魚來自三河養殖，夠新鮮。',
  source='影片字幕 + 名古屋市觀光情報／食客餐牌相核實地址、營業時間、價錢'),
 dict(venue_id='V066', main_category='景點', name_ja='犬山城下町', name_zh='犬山城下町', category='商店街',
  area='犬山', address='愛知縣犬山市犬山東古券 本町通',
  access='名鐵名古屋站搭快速特急約26分鐘到犬山站，步行約10–20分鐘到城下町（沿本町通食住行去犬山城）', hours='各店不同（核心約10:00–17:00）', closed='各店不同',
  phone='0568-61-2825（犬山市觀光協會）', price_range='免費行街；小食約¥700–1,000', chapter_start='18:07', chapter_end='21:31',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E7%8A%AC%E5%B1%B1%E5%B8%82%E7%8A%AC%E5%B1%B1%E6%9D%B1%E5%8F%A4%E5%88%B8',
  note='江戶時代町割保留至今嘅古街，主街本町通約80間店（古民家咖啡、小食、土產）；主持第四次嚟，話呢度未過度旅遊、行得舒服；由犬山站行約20分鐘食住行到犬山城腳。注意：片中食店名全部未提及（主持無講店名），細項以食物名記錄，店名未確認。',
  source='影片字幕 + 旅色／tabemaro核實地址、交通、店數'),
 dict(venue_id='V067', main_category='景點', name_ja='三光稲荷神社', name_zh='三光稻荷神社', category='神社',
  area='犬山', address='愛知縣犬山市犬山北古券41-1',
  access='名鐵犬山站步行約17分鐘；犬山遊園站步行約12分鐘；犬山城步行約5分鐘', hours='8:30–16:30', closed='年間6日休（2月、6月、10月各2日）',
  phone='0568-61-0702', price_range='境內免費', chapter_start='20:30', chapter_end='21:31',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E7%8A%AC%E5%B1%B1%E5%B8%82%E7%8A%AC%E5%B1%B1%E5%8C%97%E5%8F%A4%E5%88%B841-1',
  note='犬山城山腳，1586年創建傳說，1964年由丸之內綠地公園遷到現址；以戀愛／緣結聞名，境內姬龜神社＋粉紅心形繪馬好受歡迎；隔籬係針綱神社（主持話兩間都值得去，但今次只係行咗三光稻荷）。地址來源有出入：Aichi Now／るるぶ寫41-1，NAVITIME／犬山觀光寫65-18，兩者都係同一神社範圍。',
  source='影片字幕 + Aichi Now／るるぶ核實地址、時間、電話'),
 dict(venue_id='V068', main_category='景點', name_ja='犬山城', name_zh='犬山城', category='城堡',
  area='犬山', address='愛知縣犬山市犬山北古券65-2',
  access='名鐵犬山站步行約20分鐘（經城下町本町通）；犬山遊園站步行約15分鐘', hours='9:00–17:00（最後入場16:30）', closed='12月29–31日休',
  phone='0568-61-1711（犬山城管理事務所）', price_range='大人¥1,000、小中學生¥200（2026-03-01改定）；城＋有樂苑套票大人¥2,000', chapter_start='21:31', chapter_end='22:31',
  video_url=VIDEO7_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%84%9B%E7%9F%A5%E7%B8%A3%E7%8A%AC%E5%B1%B1%E5%B8%82%E7%8A%AC%E5%B1%B1%E5%8C%97%E5%8F%A4%E5%88%B865-2',
  note='國寶，現存天守12座之一，1537年織田信康築城，現存最古木造天守之一，約500年歷史；主持話唔使全部城都去，但呢12座現存天守一定要去，犬山城係其中一座；佢第一次嚟已經被震撼，到而家去過咁多城都依然覺得好靚。門票2026-03-01改定：大人¥550→¥1,000、小中學生¥110→¥200（2026-12-16用戶指示更新，官方觀覽案內核實）。',
  source='影片字幕 + 名古屋市觀光情報／ANA核實地址、門票、時間'),
 # --- video 8 (gC8cN8Weqzk, Yuitabi) ---
 dict(venue_id='V069', main_category='景點', name_ja='大須商店街', name_zh='大須商店街', category='商店街',
  area='大須', address='愛知県名古屋市中区大須',
  access='地下鐵鶴舞線／名城線大須観音站步行約2分鐘', hours='核心時間 11:00–19:00（各店不同）', closed='各店不同',
  phone='', price_range='免費；小食約 ¥300–1,100', chapter_start='01:33', chapter_end='02:41',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%A0%88%E5%95%86%E5%BA%97%E8%A1%97%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E5%A4%A7%E9%A0%88',
  note='再訪：與 V050 大須商店街係同一地點（另一條片）。今次主要行街睇特色小店：Alice on Wednesday 入口、推理小說專門店、古著店，只係行過望吓，冇入去；食店（コンパル、新雀）另立卡。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V070', main_category='食店', name_ja='コンパル 大須本店', name_zh='Komparu 大須本店', category='喫茶店',
  area='大須', address='愛知県名古屋市中区大須3-20-19',
  access='地下鐵鶴舞線／名城線「上前津站」步行約5分鐘', hours='8:00–19:00（L.O. 18:30）', closed='無休（1月1日除外）',
  phone='052-241-3883', price_range='約¥500–1,200／人', chapter_start='02:41', chapter_end='05:00',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%B3%E3%83%91%E3%83%AB%20%E5%A4%A7%E9%A0%88%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E5%A4%A7%E9%A0%883-20-19',
  note='名古屋老字號喫茶店；分店由片中文字「コンパル 大須本店 / Komparu Osu Main Branch」確認。營業時間來源有出入：2026年新網誌寫 8:00–19:00，まっぷる寫 8:00–20:45，呢度用較新嘅 19:00。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V071', main_category='食店', name_ja='新雀 本店', name_zh='新雀 本店', category='團子店',
  area='大須', address='愛知県名古屋市中区大須2-30-12',
  access='地下鐵鶴舞線／名城線「大須観音站」步行約5分鐘', hours='13:00–19:00', closed='不定休',
  phone='052-221-7010', price_range='團子每串 ¥100', chapter_start='05:00', chapter_end='06:08',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%96%B0%E9%9B%80%20%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E5%A4%A7%E9%A0%882-30-12',
  note='仁王門通東端老店，店前炭火手烤團子，秘傳醬汁據講用咗50年以上；只賣御手洗同黃豆粉兩款。開店時間來源有出入：まっぷる寫 13:00，るるぶ寫 12:00。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V072', main_category='景點', name_ja='熱田神宮', name_zh='熱田神宮', category='神社',
  area='熱田', address='愛知県名古屋市熱田区神宮1-1-1',
  access='名鐵神宮前站步行約3分鐘；地下鐵名城線熱田神宮西站步行約7分鐘', hours='境內24小時開放；宝物館 9:00–16:30；授与所 7:00–日落', closed='宝物館每月最後一個星期三及翌日、12/25–12/31休館',
  phone='', price_range='免費參拜；宝物館 ¥500', chapter_start='06:08', chapter_end='10:12',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%86%B1%E7%94%B0%E7%A5%9E%E5%AE%AE%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E7%86%B1%E7%94%B0%E5%8C%BA%E7%A5%9E%E5%AE%AE1-1-1',
  note='再訪：與 V048 熱田神宮係同一地點（另一條片）。今次睇神雞、千年大樟樹、信長牆、本宮參拜、買御朱印。夏天蚊多，主持俾蚊咬咗約8啖，之後買咗驅蚊用品，去要做足防蚊。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V073', main_category='食店', name_ja='あつた蓬莱軒 本店', name_zh='熱田蓬萊軒 本店', category='鰻魚飯',
  area='熱田', address='愛知県名古屋市熱田区神戸町503',
  access='地下鐵名城線「熱田神宮伝馬町站」4番出口步行約8分鐘', hours='11:30–14:00、16:30–20:30（L.O.）', closed='星期三、第2・第4個星期四（祝日營業）',
  phone='052-671-8686', price_range='¥4,950～（ひつまぶし）', chapter_start='10:25', chapter_end='11:44',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%A4%E3%81%9F%E8%93%AC%E8%8E%B1%E8%BB%92%20%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E7%86%B1%E7%94%B0%E5%8C%BA%E7%A5%9E%E6%88%B8%E7%94%BA503',
  note='1873年創業，ひつまぶし（鰻魚三食飯）發源店兼商標持有者；分店由牆上招牌同片中文字確認。散客唔可以訂位，當日10:30起派整理券（2026-08-20來源）。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V074', main_category='景點', name_ja='オアシス21', name_zh='綠洲21', category='展望台・地標',
  area='榮', address='愛知県名古屋市東区東桜1-11-1',
  access='地下鐵東山線／名城線榮站步行約3分鐘', hours='水の宇宙船 10:00–21:00；銀河の広場 6:00–23:00', closed='無休（水の宇宙船 2026-11-04 至 2027-04-30 閉館維修）',
  phone='', price_range='入場免費', chapter_start='11:44', chapter_end='13:33',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%AA%E3%82%A2%E3%82%B7%E3%82%B921%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E6%9D%B1%E5%8C%BA%E6%9D%B1%E6%A1%9C1-11-1',
  note='再訪：與 V040 綠洲21係同一地點（另一條片）。今次係夜晚睇燈飾。注意：水の宇宙船 2026-11-04 至 2027-04-30 閉館維修，拍攝當時正常開放，但2026年12月去會食閉門羹。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V075', main_category='酒店', name_ja='ヴィアイン名古屋新幹線口', name_zh='Via Inn 名古屋新幹線口', category='商務酒店',
  area='名古屋站', address='愛知県名古屋市中村区竹橋町4-5',
  access='JR名古屋站太閤通口（新幹線口）步行約4–5分鐘', hours='Check-in 15:00／Check-out 10:00', closed='無休',
  phone='052-453-5489', price_range='約¥7,900～／晚（單人房，外部參考）', chapter_start='13:33', chapter_end='16:01',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%B4%E3%82%A3%E3%82%A2%E3%82%A4%E3%83%B3%E5%90%8D%E5%8F%A4%E5%B1%8B%E6%96%B0%E5%B9%B9%E7%B7%9A%E5%8F%A3%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E7%AB%B9%E6%A9%8B%E7%94%BA4-5',
  note='JR西日本集團酒店；酒店名由夜晚招牌同片中文字確認。1樓有便利店，大堂有自助備品（JTB指2025-06-01起備品安排有變）。房價主持冇提，外部價隨日期／方案變。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V076', main_category='食店', name_ja='ぴよりんvillage', name_zh='Piyorin Village（小雞布甸村）', category='咖啡・甜品',
  area='名古屋站', address='愛知県名古屋市中村区名駅1-1-4 JR名古屋駅 名古屋中央通り',
  access='JR名古屋站中央改札步行約1分鐘', hours='咖啡 7:00–22:00（L.O. 21:30）；物販 6:30–21:30', closed='無休',
  phone='', price_range='甜品 ¥600–1,680', chapter_start='16:40', chapter_end='18:47',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%81%B4%E3%82%88%E3%82%8A%E3%82%93village%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%851-1-4%20JR%E5%90%8D%E5%8F%A4%E5%B1%8B%E9%A7%85%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E4%B8%AD%E5%A4%AE%E9%80%9A%E3%82%8A',
  note='2026-06-15開業，咖啡＋物販複合店，59個座位；2026年來源指每人最少一杯飲品、用餐限90分鐘。village版小雞布甸係咖啡店限定。電話未查到／未確認。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V077', main_category='景點', name_ja='名古屋城', name_zh='名古屋城', category='城堡',
  area='名古屋城', address='愛知県名古屋市中区本丸1-1',
  access='地下鐵名城線「名古屋城站」步行約5分鐘', hours='9:00–16:30（城門17:00關；本丸御殿入場至16:00）', closed='12/29–1/1',
  phone='', price_range='¥1,000（成人，2026-10-01起）', chapter_start='18:47', chapter_end='21:47',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%9F%8E%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%9C%AC%E4%B8%B81-1',
  note='再訪：與 V054 名古屋城係同一地點（另一條片）。天守閣內部自2018年5月起因耐震問題關閉，只可以睇外觀。夏天好熱，主持熱到頭痛頭暈。門票價係2026-10-01加價後現價，拍攝時未加價，主持冇提票價。注意：舊卡 V054／V055 嘅 access 原寫「市役所站」，該站已改名「名古屋城站」，已於第八條片合併時一併修正。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V078', main_category='食店', name_ja='矢場とん 名古屋城金シャチ横丁店', name_zh='矢場とん 名古屋城金鯱橫丁店', category='味噌豬排',
  area='名古屋城', address='愛知県名古屋市中区三の丸1-2-5',
  access='地下鐵名城線「名古屋城站」7番出口步行約10分鐘', hours='10:30–17:30（L.O. 17:00）', closed='無休',
  phone='052-231-8810', price_range='約¥1,660–2,210／人', chapter_start='21:47', chapter_end='23:34',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%9F%A2%E5%A0%B4%E3%81%A8%E3%82%93%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%9F%8E%E9%87%91%E3%82%B7%E3%83%A3%E3%83%81%E6%A8%AA%E4%B8%81%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E4%B8%89%E3%81%AE%E4%B8%B81-2-5',
  note='同 V017 矢場とん唔同分店（V017 係三井Outlet Park 爵士之夢長島美食廣場店，呢間係名古屋城金鯱橫丁義直區店）；店內有手信區。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V079', main_category='景點', name_ja='ノリタケの森', name_zh='Noritake 之森', category='庭園・陶藝',
  area='則武新町', address='愛知県名古屋市西区則武新町3-1-36',
  access='地下鐵東山線「亀島站」步行約5分鐘；JR名古屋站步行約15分鐘', hours='10:00–17:00（園區）；畫廊・商店 10:00–18:00', closed='星期一（祝日順延至翌日）、年末年始',
  phone='052-561-7114', price_range='入園免費；工藝中心・博物館 大人¥500', chapter_start='23:34', chapter_end='24:27',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%8E%E3%83%AA%E3%82%BF%E3%82%B1%E3%81%AE%E6%A3%AE%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E8%A5%BF%E5%8C%BA%E5%89%87%E6%AD%A6%E6%96%B0%E7%94%BA3-1-36',
  note='Noritake 1904年創業地，2001年改建成複合園區；主持只係行園區，冇入收費嘅工藝中心／博物館。隔籬就係 AEON Mall。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V080', main_category='零售', name_ja='イオンモール名古屋ノリタケガーデン', name_zh='AEON Mall 名古屋 Noritake Garden', category='商場',
  area='則武新町', address='愛知県名古屋市西区則武新町3-1-17',
  access='地下鐵東山線「亀島站」步行約5分鐘', hours='專門店 10:00–21:00；餐廳 11:00–22:00', closed='無休',
  phone='052-587-1600', price_range='免費入場', chapter_start='24:27', chapter_end='25:34',
  video_url=VIDEO8_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%A4%E3%82%AA%E3%83%B3%E3%83%A2%E3%83%BC%E3%83%AB%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%8E%E3%83%AA%E3%82%BF%E3%82%B1%E3%82%AC%E3%83%BC%E3%83%87%E3%83%B3%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E8%A5%BF%E5%8C%BA%E5%89%87%E6%AD%A6%E6%96%B0%E7%94%BA3-1-17',
  note='2021-10-27開業，約150間店。主持只講「Noritake 之森隔籬間 AEON」，商場身份由位置同網上資料核實。TSUTAYA BOOKSTORE 跨1–2樓，巨大書架其實約4米高，靠天花鏡反射先顯得巨大。',
  source='Yuitabi《名古屋のグルメと観光を楽しむ1泊2日》gC8cN8Weqzk'),
 dict(venue_id='V081', main_category='食店', name_ja='あつた蓬莱軒 本店', name_zh='熱田蓬萊軒 本店', category='鰻魚飯',
  area='熱田', address='愛知縣名古屋市熱田區神戶町503',
  access='地下鐵名城線熱田神宮傳馬町站步行約7分鐘', hours='11:30–14:00（L.O.）、16:30–20:30（L.O.）', closed='星期三、第2及第4個星期四（公眾假期營業，另有補休）',
  phone='052-671-8686', price_range='約¥4,950／人（ひつまぶし，外部參考）', chapter_start='00:25', chapter_end='01:27',
  video_url=VIDEO9_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%A4%E3%81%9F%E8%93%AC%E8%8E%B1%E8%BB%92%20%E6%9C%AC%E5%BA%97%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E7%86%B1%E7%94%B0%E5%8C%BA%E7%A5%9E%E6%88%B8%E7%94%BA503',
  note='再訪：與 V073 熱田蓬萊軒 本店係同一間店（另一條片），今次係夜晚到訪。片中畫面左上角有店名及地址「あつた蓬莱軒 本店 愛知県名古屋市熱田区神戸町503」，分店已確認。主持介紹：明治6年（1873年）創業、鰻魚飯三吃發源店。單品唔接受預約，當日派整理券（外部資料）。價錢片中未提及，外部參考見細項。',
  source='叔叔出行了《【日本走走】人生必看！「名花之里」日本最大燈光秀 & 必吃鰻魚飯 #なばなの里》（2026-02-01，8:15）'),
 dict(venue_id='V082', main_category='景點', name_ja='なばなの里', name_zh='名花之里', category='燈飾・花園',
  area='長島（三重縣桑名市）', address='三重縣桑名市長島町駒江漆畑270',
  access='近鐵名古屋站乘近鐵名古屋線至近鐵長島站（準急約25分鐘），轉乘三重交通直通巴士約10分鐘；或名鐵巴士中心乘高速巴士約35分鐘', hours='燈飾期間10:00開園，閉園21:00或22:00（視乎日子，點燈跟日落）；12月23–25日特別營業15:00起、要日期指定票', closed='不定期（2026–27季1月6–7日休園，出發前查官方日曆）',
  phone='0594-41-0787', price_range='燈飾期間入村料成人¥2,500–3,000（視乎日子，含¥1,000園內金券及秋海棠花園入館）', chapter_start='01:27', chapter_end='07:38',
  video_url=VIDEO9_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%81%AA%E3%81%B0%E3%81%AA%E3%81%AE%E9%87%8C%20%E4%B8%89%E9%87%8D%E7%9C%8C%E6%A1%91%E5%90%8D%E5%B8%82%E9%95%B7%E5%B3%B6%E7%94%BA%E9%A7%92%E6%B1%9F%E6%BC%86%E7%95%91270',
  note='再訪：與 V023、V028 名花之里係同一地點（另一條片），今次係冬季燈飾季夜晚到訪（紅葉季）。位於三重縣桑名市長島，唔係名古屋市內。燈飾期間2025-10-18至2026-05-31（官方），主持話通常10月底至翌年5月。主持整體推薦：鍾意影相嘅人好值得去，親眼睇靚過佢影嘅相；時間夠建議玩一整日（日頭睇花田、夜晚睇燈）。',
  source='叔叔出行了《【日本走走】人生必看！「名花之里」日本最大燈光秀 & 必吃鰻魚飯 #なばなの里》（2026-02-01，8:15）'),
 dict(venue_id='V083', main_category='零售', name_ja='名古屋三越 栄店', name_zh='名古屋三越榮店', category='百貨公司',
  area='榮', address='愛知縣名古屋市中區榮3-5-1',
  access='地下鐵東山線・名城線榮站直結（地下街連接）', hours='B2–3F及9F餐廳 10:00–20:00；4–9F（餐廳除外）10:00–19:00', closed='1月1日（不定休）',
  phone='052-252-1111', price_range='免費入場；店內消費另計', chapter_start='00:55', chapter_end='01:02',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E4%B8%89%E8%B6%8A%20%E6%A0%84%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E6%A6%AE3-5-1',
  note='榮商圈大型商場之一，主持列舉「三越、松坂屋、PARCO等等」時畫面影到三越地下入口（MITSUKOSHI招牌）。主持冇入內介紹個別店舖。營業時間為外部核實（NAVITIME／官方資料，2026-12-11查）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V084', main_category='零售', name_ja='松坂屋名古屋店', name_zh='松坂屋名古屋店', category='百貨公司',
  area='榮', address='愛知縣名古屋市中區榮3-16-1',
  access='地下鐵名城線矢場町站5・6號出口地下通路直結；榮站16號出口步行約5分鐘', hours='各館3F以下 10:00–20:00；4F以上 10:00–19:00（本館4F至20:00）；餐廳 11:00–22:00', closed='1月1日（不定休）',
  phone='050-1782-7000', price_range='免費入場；店內消費另計', chapter_start='00:57', chapter_end='01:08',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%9D%BE%E5%9D%82%E5%B1%8B%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E6%A6%AE3-16-1',
  note='榮商圈大型商場之一。注意：主持提及松坂屋嗰陣畫面影嘅其實係三越入口，冇影到松坂屋外觀；其後Pokemon Center畫面係松坂屋本館5F入面（主持旁白將佢歸入PARCO介紹，實際位置喺松坂屋，見細項）。本館・南館・北館三館組成。營業時間外部核實（るるぶ，2026-12-11查）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V085', main_category='零售', name_ja='名古屋パルコ', name_zh='名古屋PARCO', category='購物中心',
  area='榮', address='愛知縣名古屋市中區榮3-29-1',
  access='地下鐵名城線矢場町站4號出口步行約1分鐘；榮站步行約5分鐘', hours='10:00–20:00（部分來源列10:00–21:00）', closed='不定休（南館2027-02-28閉館）',
  phone='', price_range='免費入場；店內消費另計', chapter_start='01:00', chapter_end='01:16',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%91%E3%83%AB%E3%82%B3%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E6%A6%AE3-29-1',
  note='再訪：與 V044 名古屋PARCO 係同一間商場（另一條片）。今次主持集中介紹卡通/IP店舖：東館3F係2025-04-25開幕嘅Kiddy Land大型複合店（ちいかわらんど、Snoopy Town、miffy style、角落生物等同層），東館4F有animate。營業時間來源有出入（animate官方列10:00–20:00並註明跟PARCO時間；舊資料列10:00–21:00），出發前查官方。南館2027-02-28閉館（外部資料）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V086', main_category='零售', name_ja='サカエチカ', name_zh='榮站地下街（Sakaechika）', category='地下街',
  area='榮', address='愛知縣名古屋市中區榮3-4-6先',
  access='地下鐵東山線・名城線榮站直結；名鐵瀨戶線榮町站直結', hours='店舖約10:00–20:00（各店不同）；通路開放7:00–24:00', closed='2月及8月各1日（另有元旦休資料）',
  phone='052-962-6061', price_range='免費入場；店內消費另計', chapter_start='01:16', chapter_end='01:26',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%82%AB%E3%82%A8%E3%83%81%E3%82%AB%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E6%A6%AE3-4-6%E5%85%88',
  note='主持介紹榮站大型地下街，有好多不同小店。畫面右邊見tutuanna GRANDE招牌，經官方樓層圖核實該店喺サカエチカ東通路，故確認係Sakaechika（主持冇講地下街名）。連接三越、BINO榮、Skyle等商場。營業時間外部核實（駅探／官方資料，2026-12-11查）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V087', main_category='景點', name_ja='オアシス21', name_zh='綠洲21', category='複合設施',
  area='榮', address='愛知縣名古屋市東區東櫻1-11-1',
  access='地下鐵東山線・名城線榮站東改札直結；名鐵瀨戶線榮町站直結', hours='水之宇宙船10:00–21:00；物販店10:00–21:00；飲食店10:00–22:00', closed='無休（水之宇宙船2026-11-04至2027-04-30閉館維修）',
  phone='', price_range='入場免費；店內消費另計', chapter_start='01:23', chapter_end='01:53',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%AA%E3%82%A2%E3%82%B7%E3%82%B921%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E6%9D%B1%E5%8D%80%E6%9D%B1%E6%AB%BB1-11-1',
  note='再訪：與 V040／V074 綠洲21 係同一地點。主持話係名古屋必到景點，太空船造型玻璃天台好特別，地下層有多間商店餐廳。重要：水之宇宙船2026-11-04至2027-04-30閉館維修（外部資料，2026年12月去會見到閉館，地下店舖情況出發前查官方）。片中標示地址「名古屋市東區東櫻1-11-1」。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V088', main_category='景點', name_ja='中部電力 MIRAI TOWER', name_zh='中部電力MIRAI TOWER（舊名古屋電視塔）', category='展望塔',
  area='榮／久屋大通', address='愛知縣名古屋市中區錦3-6-15先',
  access='地下鐵名城線・櫻通線久屋大通站4B出口即達；榮站3・4號出口步行約3分鐘', hours='展望台平日・星期日10:00–21:00（最後入場20:40）；星期六10:00–21:40（最後入場21:20）', closed='無休（年約2日維修休館）',
  phone='052-971-8546', price_range='展望台大人¥1,300（外部參考）', chapter_start='01:58', chapter_end='02:03',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E9%83%A8%E9%9B%BB%E5%8A%9B%20MIRAI%20TOWER%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E9%8C%A63-6-15%E5%85%88',
  note='主持列為榮站商圈景點之一，畫面標示「中部電力MIRAI TOWER 名古屋市中區錦3-6-15」，冇上展望台。1954年建成，日本首座集約電波鐵塔，高180m，2022年列國重要文化財（外部資料）。2026-11-16至2027-02-28夜間有NAKED燈光活動，夜間大人¥1,800（外部資料，2026-12-11查）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V089', main_category='景點', name_ja='久屋大通公園', name_zh='久屋大通公園', category='公園',
  area='榮／久屋大通', address='愛知縣名古屋市中區丸之內3丁目／錦3丁目一帶',
  access='地下鐵名城線・櫻通線久屋大通站即達；榮站步行約3分鐘', hours='24小時開放（公園）；RAYARD店舖約10:00–21:00（各店不同）', closed='',
  phone='', price_range='免費；店內消費另計', chapter_start='02:01', chapter_end='02:10',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B9%85%E5%B1%8B%E5%A4%A7%E9%80%9A%E5%85%AC%E5%9C%92%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E4%B8%B8%E4%B9%8B%E5%85%A73%E4%B8%81%E7%9B%AE%EF%BC%8F%E9%8C%A63%E4%B8%81%E7%9B%AE%E4%B8%80%E5%B8%B6',
  note='再訪：與 V026 久屋大通公園 係同一地點。主持列為榮站商圈景點，畫面標示「久屋大通公園（Hisaya-odori Park）」，影到水景廣場同RAYARD商業設施餐廳。公園2020年重整後有RAYARD Hisaya-odori Park商店餐廳（外部資料）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V090', main_category='景點', name_ja='サンシャインサカエ Sky-Boat', name_zh='榮的摩天輪 Sky-Boat', category='摩天輪',
  area='榮', address='愛知縣名古屋市中區錦3-24-4',
  access='地下鐵東山線・名城線榮站8號出口直結（Sunshine Sakae 3F搭乘）', hours='12:00–22:00（最後搭乘21:45）', closed='不定休',
  phone='052-310-2211', price_range='每位¥600（外部參考）', chapter_start='02:09', chapter_end='02:17',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%B5%E3%83%B3%E3%82%B7%E3%83%A3%E3%82%A4%E3%83%B3%E3%82%B5%E3%82%AB%E3%82%A8%20Sky-Boat%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E9%8C%A63-24-4',
  note='主持稱為「大型地標摩天輪」，畫面標示「榮的摩天輪 名古屋市中區錦3-24-4」，夜晚影到燈飾。摩天輪位於Sunshine Sakae大樓外牆，直徑約40m、最高點52m、28個4人車廂、一圈約15分鐘（外部資料）。主持冇乘搭。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V091', main_category='零售', name_ja='ドン・キホーテ栄本店', name_zh='唐吉訶德榮本店', category='綜合折扣店',
  area='榮', address='愛知縣名古屋市中區錦3-17-15',
  access='地下鐵東山線・名城線榮站1號出口即達', hours='24小時營業', closed='無休',
  phone='0570-060-211', price_range='免費入場；店內消費另計', chapter_start='02:13', chapter_end='02:19',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%89%E3%83%B3%E3%83%BB%E3%82%AD%E3%83%9B%E3%83%BC%E3%83%86%E6%A0%84%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E9%8C%A63-17-15',
  note='主持話摩天輪正對面有「唐吉訶德旗艦店」；實際店名為ドン・キホーテ栄本店（榮Nanairo大樓1–4F，24小時營業，外部核實）。附近另有榮三丁目店（9:00–翌1:00），唔好混淆。主持冇入內拍攝。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V092', main_category='景點', name_ja='大須商店街', name_zh='大須商店街', category='商店街',
  area='大須', address='愛知縣名古屋市中區大須',
  access='地下鐵鶴舞線大須觀音站2號出口即達；名城線上前津站步行約5分鐘', hours='核心時間約11:00–19:00（各店不同）', closed='各店不同（不少店星期三休）',
  phone='', price_range='免費；小食另計', chapter_start='02:26', chapter_end='03:12',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%A0%88%E5%95%86%E5%BA%97%E8%A1%97%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E5%A4%A7%E9%A0%88',
  note='再訪：與 V050／V069 大須商店街 係同一地點。主持非常推薦：地道氛圍，似東京淺草加大阪心齋橋混合版，充滿懷舊風格，有懷舊玩具店、古著店、電器店、精品店、日式小吃店，仲可以感受當地文化氣氛，話係名古屋特有。約1,200間店（外部資料）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V093', main_category='景點', name_ja='大須観音（真福寺宝生院）', name_zh='大須觀音（真福寺寶生院）', category='寺廟',
  area='大須', address='愛知縣名古屋市中區大須2-21-47',
  access='地下鐵鶴舞線大須觀音站2號出口步行約3分鐘', hours='本堂6:00–19:00；境內24小時', closed='無休',
  phone='', price_range='免費', chapter_start='03:00', chapter_end='03:16',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%A0%88%E8%A6%B3%E9%9F%B3%EF%BC%88%E7%9C%9F%E7%A6%8F%E5%AF%BA%E5%AE%9D%E7%94%9F%E9%99%A2%EF%BC%89%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8D%80%E5%A4%A7%E9%A0%882-21-47',
  note='再訪：與 V051 大須觀音 係同一地點。主持將大須商店街連同觀音一齊推薦，話可以深入感受當地文化氣氛、係名古屋特有；畫面標示「大須觀音（真福寺寶生院）名古屋市中區大須2-21-47」，影到本堂外觀同旗幟。主持冇入內參拜拍攝。每月18日及28日有市集（外部資料）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V094', main_category='零售', name_ja='名鉄百貨店本店', name_zh='名鐵百貨店本店（已結業）', category='百貨公司',
  area='名古屋站', address='愛知縣名古屋市中村區名駅1-2-4',
  access='名鐵名古屋站直結；JR名古屋站步行約3分鐘', hours='已結業（結業前約10:00–20:00）', closed='2026-02-28結業',
  phone='', price_range='免費入場；店內消費另計', chapter_start='03:31', chapter_end='03:38',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E9%89%84%E7%99%BE%E8%B2%A8%E5%BA%97%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8D%80%E5%90%8D%E9%A7%851-2-4',
  note='重要：名鐵百貨店本店已於2026-02-28結業（71年歷史，因名古屋站前再開發；中日新聞等報道，2026-12-11查）。影片2025-12-29上載、拍攝時仍在營業，主持介紹裡面有Loft、MUJI，現時已去唔到。畫面為站前行人路加「名鐵百貨」字幕，背景見NITORI本館7F等招牌。V034名鐵商店原位於其メンズ館1F，同樣受結業影響。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V095', main_category='零售', name_ja='ジェイアール名古屋タカシマヤ', name_zh='JR名古屋高島屋', category='百貨公司',
  area='名古屋站', address='愛知縣名古屋市中村區名駅1-1-4（JRセントラルタワーズ內）',
  access='JR名古屋站直結（櫻通口）', hours='10:00–20:00（部分店舖不同）', closed='不定休',
  phone='052-566-1101', price_range='免費入場；店內消費另計', chapter_start='03:38', chapter_end='03:45',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%B8%E3%82%A7%E3%82%A4%E3%82%A2%E3%83%BC%E3%83%AB%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%82%BF%E3%82%AB%E3%82%B7%E3%83%9E%E3%83%A4%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8D%80%E5%90%8D%E9%A7%851-1-4%EF%BC%88JR%E3%82%BB%E3%83%B3%E3%83%88%E3%83%A9%E3%83%AB%E3%82%BF%E3%83%AF%E3%83%BC%E3%82%BA%E5%85%A7%EF%BC%89',
  note='主持介紹JR高島屋有TOKYU HANDS、BIG CAMERA、UNIQLO、GU。位置更正（外部核實）：ハンズ名古屋店喺JRセントラルタワーズ5–11F；ビックカメラ、UNIQLO、GU喺相連嘅JRゲートタワー（ビックカメラ9–10F、UNIQLO/GU 11F），唔係全部喺高島屋百貨入面。畫面為站前行人路加字幕，主持冇入內拍攝。ハンズ名古屋店預定2027年1月閉店（外部資料）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V096', main_category='零售', name_ja='近鉄パッセ', name_zh="近鐵Pass'e（已結業）", category='購物中心',
  area='名古屋站', address='愛知縣名古屋市中村區名駅1-2-2',
  access='近鐵名古屋站直結；JR名古屋站步行約3分鐘', hours='已結業（結業前B1F 10:00–20:30、1–7F 10:00–20:00、8–9F 10:00–21:00）', closed='2026-02-28結業',
  phone='', price_range='免費入場；店內消費另計', chapter_start='03:45', chapter_end='04:04',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E8%BF%91%E9%89%84%E3%83%91%E3%83%83%E3%82%BB%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8D%80%E5%90%8D%E9%A7%851-2-2',
  note="再訪：與 V056 近鐵Passe 係同一商場。重要：近鐵Pass'e（近鐵百貨店名古屋店）已於2026-02-28與名鐵百貨店本店同日結業（中日新聞報道，2026-12-11查）。影片拍攝時仍在營業，主持介紹OnePiece、一番賞、TOWER RECORDS、少女服裝品牌，話經過名古屋車站唔好錯過、可以行足一整天；現時已去唔到。",
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V097', main_category='食店', name_ja='名古屋・驛麺通り', name_zh='名古屋驛麵通（拉麵街）', category='拉麵街',
  area='名古屋站', address='愛知縣名古屋市中村區名駅1-1-4 JR名古屋駅1F',
  access='JR名古屋站中央通路南側（新幹線南口改札步行約2–3分鐘，改札外）', hours='約11:00–22:00（L.O.21:30，各店不同）', closed='無休（跟車站）',
  phone='', price_range='拉麵約¥1,000前後（未提及，外部印象）', chapter_start='04:04', chapter_end='04:20',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%BB%E9%A9%9B%E9%BA%BA%E9%80%9A%E3%82%8A%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8D%80%E5%90%8D%E9%A7%851-1-4%20JR%E5%90%8D%E5%8F%A4%E5%B1%8B%E9%A7%851F',
  note='主持建議逛街休息去名古屋車站拉麵街，有好多不同拉麵選擇。畫面標示「名古屋驛麵通 名古屋市中村區名駅1-1-4 JR名古屋駅」，影到店舖指南牌同餐牌燈箱（營業時間11:00–22:00）。主持冇逐間介紹、冇試食，價錢未提及。店舖名單為外部核實（JR東海官方2016年資料及一風堂現況）。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V098', main_category='零售', name_ja='ららぽーと名古屋みなとアクルス', name_zh='Lalaport名古屋港AQULS', category='購物中心',
  area='港區／港明', address='愛知縣名古屋市港區港明2-3-2',
  access='地下鐵名港線港區役所站2號出口步行約2分鐘', hours='物販・服務・美食廣場平日10:00–20:00、土日祝10:00–21:00；餐廳街平日11:00–21:00、土日祝11:00–22:00', closed='不定休',
  phone='052-651-3400', price_range='免費入場；店內消費另計', chapter_start='04:20', chapter_end='05:06',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%89%E3%82%89%E3%81%BD%E3%83%BC%E3%81%A8%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%81%BF%E3%81%AA%E3%81%A8%E3%82%A2%E3%82%AF%E3%83%AB%E3%82%B9%20%E6%84%9B%E7%9F%A5%E7%B8%A3%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E6%B8%AF%E5%8D%80%E6%B8%AF%E6%98%8E2-3-2',
  note='主持每次去日本都鍾意逛Lalaport，話空間大寬敞、超過200間店舖、店舖大間貨品齊、逛得舒服，有Food Court適合一家大細，定期有展覽；唔去Outlet或者一家大細出行非常推薦。畫面標示「Lalaport 名古屋市港區港明2-3-2」。官方資料約206間店（2025年2月，三井不動產），與主持講法吻合。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V099', main_category='零售', name_ja='三井アウトレットパーク ジャズドリーム長島', name_zh='三井Outlet Park爵士之夢長島', category='Outlet',
  area='長島／桑名市', address='三重縣桑名市長島町浦安368',
  access='近鐵名古屋站乘直通巴士／近鐵長島站轉巴士；主持話有直通車', hours='店舖10:00–20:00；美食廣場平日11:00–21:00、土日祝10:30–21:00', closed='不定休',
  phone='0594-45-8700', price_range='入場免費；店內消費另計', chapter_start='05:06', chapter_end='05:34',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E4%BA%95%E3%82%A2%E3%82%A6%E3%83%88%E3%83%AC%E3%83%83%E3%83%88%E3%83%91%E3%83%BC%E3%82%AF%20%E3%82%B8%E3%83%A3%E3%82%BA%E3%83%89%E3%83%AA%E3%83%BC%E3%83%A0%E9%95%B7%E5%B3%B6%20%E4%B8%89%E9%87%8D%E7%B8%A3%E6%A1%91%E5%90%8D%E5%B8%82%E9%95%B7%E5%B3%B6%E7%94%BA%E6%B5%A6%E5%AE%89368',
  note='再訪：與 V021／V030／V038 三井Outlet Park爵士之夢長島 係同一地點。主持話講Shopping當然唔少得Outlet，呢度係日本規模最大Outlet之一，由名古屋前往方便、有直通車，之前拍過詳細交通片。注意位於三重縣桑名市，唔係名古屋市內。營業時間沿用V021記錄。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V100', main_category='活動', name_ja='ナガシマリゾート', name_zh='長島溫泉度假村', category='溫泉度假村',
  area='長島／桑名市', address='三重縣桑名市長島町浦安333',
  access='近鐵長島站轉巴士約10分鐘；與Outlet相鄰', hours='各設施不同（湯浴之島約9:30–21:00，見V029）', closed='各設施不同',
  phone='0594-45-1111', price_range='各設施收費不同（未提及）', chapter_start='05:32', chapter_end='05:42',
  video_url=VIDEO10_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%8A%E3%82%AC%E3%82%B7%E3%83%9E%E3%83%AA%E3%82%BE%E3%83%BC%E3%83%88%20%E4%B8%89%E9%87%8D%E7%B8%A3%E6%A1%91%E5%90%8D%E5%B8%82%E9%95%B7%E5%B3%B6%E7%94%BA%E6%B5%A6%E5%AE%89333',
  note='主持話Outlet隔離有長島溫泉度假村，方便補充體力再血拼多一天，畫面影到度假村拱門同遊樂園過山車。與 V029 長島溫泉湯浴之島 係同一度假區內設施。主持今次冇入內浸溫泉或玩遊樂設施，價錢未提及。位於三重縣桑名市，唔係名古屋市內。',
  source="旅玩家 (ZZ's Travel)《名古屋購物攻略｜5 大必買熱點一次睇！Outlet・商場・藥妝全攻略》（2025-12-29，6:37）"),
 dict(venue_id='V101', main_category='活動', name_ja='名古屋クリスマスマーケット2026（久屋大通公園 エディオン久屋広場・エンゼル広場）', name_zh='名古屋聖誕市集2026（久屋大通公園）', category='聖誕市集',
  area='榮', address='愛知縣名古屋市中區榮3丁目 久屋大通公園 エディオン久屋広場・エンゼル広場',
  access='地下鐵矢場町站6號出口步行2分／榮站13・16號出口步行5分', hours='2026-12-04至12-25；平日16:00–21:00、土日11:00–21:00、12/24–25 14:00–21:00', closed='期間內無休（惡劣天氣可能縮短／中止）',
  phone='052-954-1195（開催時間內，外部資料）', price_range='入場無料（飲食・物販・遊具另計）', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B9%85%E5%B1%8B%E5%A4%A7%E9%80%9A%E5%85%AC%E5%9C%92%20%E3%82%A8%E3%83%87%E3%82%A3%E3%82%AA%E3%83%B3%E4%B9%85%E5%B1%8B%E5%BA%83%E5%A0%B4%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843%E4%B8%81%E7%9B%AE',
  note='再訪地點：久屋大通公園已喺資料庫出現（V026、V089），今次係公園入面嘅聖誕市集活動，另立新卡。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。第12屆，主辦東海テレビ・中日新聞；生モミの木大聖誕樹、德國料理同歐洲雜貨攤位。外部核實：nagoyaevent.com／japan-event.info（引官方資料，2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V102', main_category='活動', name_ja='ラグーナ イルミネーション「光と水のカーニバル」（ラグーナテンボス ラグナシア）', name_zh='Laguna燈飾「光與水的嘉年華」（蒲郡Lagunasia）', category='燈飾',
  area='蒲郡市', address='愛知縣蒲郡市海陽町2-3 ラグーナテンボス ラグナシア',
  access='JR／名鐵蒲郡站轉巴士約15分', hours='2026-11-08至2027-04-04；點燈日落至閉園（閉園時間隨日子變）', closed='有休園日（1–2月多個平日，查官方日曆）',
  phone='', price_range='燈飾觀覽無料，須另購Lagunasia入園券（大人¥2,300起）', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%A9%E3%82%B0%E3%83%BC%E3%83%8A%E3%83%86%E3%83%B3%E3%83%9C%E3%82%B9%20%E3%83%A9%E3%82%B0%E3%83%8A%E3%82%B7%E3%82%A2%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E8%92%B2%E9%83%A1%E5%B8%82%E6%B5%B7%E9%99%BD%E7%94%BA2-3',
  note='唔喺名古屋市內，喺愛知縣蒲郡市海邊主題公園Lagunasia。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。外部核實：るるぶ&more／Walkerplusイルミガイド／PR TIMES官方新聞稿（2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V103', main_category='活動', name_ja='ISOGAI花火劇場 in 名古屋港（名古屋港ガーデンふ頭）', name_zh='ISOGAI花火劇場 in 名古屋港', category='煙花',
  area='名古屋港', address='愛知縣名古屋市港區港町1-1 名古屋港ガーデンふ頭',
  access='地下鐵名城線名古屋港站步行約5分', hours='2026-12-26（六）開場17:00／開演18:30／終演19:15予定', closed='雨雪照常；荒天順延至12/27（日），再荒天中止；當日正午官方公布',
  phone='052-212-1603（一般社団法人ISOGAI花火劇場，週一至五11:00–18:00）', price_range='全席個人協賛席，須購票（S席¥5,890起）', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E6%B8%AF%E3%82%AC%E3%83%BC%E3%83%87%E3%83%B3%E3%81%B5%E9%A0%AD%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E6%B8%AF%E5%8C%BA%E6%B8%AF%E7%94%BA1-1',
  note='全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。音樂加故事嘅「ドラマチックハナビ」，2026年主題係安徒生《雪の女王》改編（外部核實）。會場全區協賛席，冇免費觀賞區，冇票入唔到；專用停車場冇。外部核實：愛知縣官方觀光網站Aichi Now／名古屋コンシェルジュ（2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V104', main_category='活動', name_ja='デンパーク ウィンターフェスティバル（安城産業文化公園デンパーク）', name_zh='Denpark冬日祭典（安城產業文化公園）', category='燈飾・煙花',
  area='安城市', address='愛知縣安城市赤松町梶1 安城産業文化公園デンパーク',
  access='JR安城站／名鐵新安城站轉巴士前往（車程較長，建議查官方交通頁）', hours='2026-11-21至2027-01-11；9:30開園，閉園19:00／20:00／21:00（隨日子變）', closed='星期二（祝日順延翌平日）、12/31、1/1；12/29照常開園',
  phone='', price_range='須入園料（大人¥700）', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%AE%89%E5%9F%8E%E7%94%A3%E6%A5%AD%E6%96%87%E5%8C%96%E5%85%AC%E5%9C%92%E3%83%87%E3%83%B3%E3%83%91%E3%83%BC%E3%82%AF%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%AE%89%E5%9F%8E%E5%B8%82%E8%B5%A4%E6%9D%BE%E7%94%BA%E6%A2%B61',
  note='唔喺名古屋市內，喺愛知縣安城市。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。北歐聖誕主題燈飾、高8米生木聖誕樹。外部核實：愛知縣官方觀光網站Aichi Now（2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V105', main_category='活動', name_ja='138ウィンターイルミ2026（国営木曽三川公園138タワーパーク）', name_zh='138冬日燈飾2026（一宮138塔公園）', category='燈飾',
  area='一宮市', address='愛知縣一宮市光明寺字浦崎21-3 国営木曽三川公園138タワーパーク',
  access='JR尾張一宮站轉巴士約20分', hours='2026-11-21至12-30、2027-01-02至01-03；點燈17:00–21:00', closed='12/31、1/1唔舉行',
  phone='', price_range='入場無料（展望塔另收費）', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%9B%BD%E5%96%B6%E6%9C%A8%E6%9B%BD%E4%B8%89%E5%B7%9D%E5%85%AC%E5%9C%92138%E3%82%BF%E3%83%AF%E3%83%BC%E3%83%91%E3%83%BC%E3%82%AF%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E4%B8%80%E5%AE%AE%E5%B8%82%E5%85%89%E6%98%8E%E5%AF%BA%E5%AD%97%E6%B5%A6%E5%B4%8E21-3',
  note='唔喺名古屋市內，喺愛知縣一宮市。主題「LINK～繋がる光の物語～」，園內12個燈飾點、約40萬球LED。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。外部核實：国営木曽三川公園官方頁／Aichi Now（2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V106', main_category='活動', name_ja='セントレアクリスマス2026（中部国際空港セントレア）', name_zh='Centrair聖誕2026（中部國際機場）', category='聖誕燈飾',
  area='常滑市', address='愛知縣常滑市セントレア1-1 中部国際空港 第1ターミナル・フライト・オブ・ドリームズ',
  access='名鐵中部國際空港站步行約1分', hours='2026-11-07至12-25；第1ターミナル4F 6:00–22:30、フライトパーク10:00–17:00、シアトルテラス10:00–18:30', closed='期間內每日（跟設施營業時間）',
  phone='', price_range='観覧無料', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B8%AD%E9%83%A8%E5%9B%BD%E9%9A%9B%E7%A9%BA%E6%B8%AF%E3%82%BB%E3%83%B3%E3%83%88%E3%83%AC%E3%82%A2%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%B8%B8%E6%BB%91%E5%B8%82%E3%82%BB%E3%83%B3%E3%83%88%E3%83%AC%E3%82%A21-1',
  note='唔喺名古屋市內，喺常滑市中部國際機場入面。主題「The Gift of Time」，兩棵象徵聖誕樹：紅色Bloom Red Tree（第1ターミナル4Fイベントプラザ）同白色White Christmas Tree（フライト・オブ・ドリームズ1F）。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。外部核實：中部國際空港官方頁centrair.jp／Aichi Now（2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V107', main_category='活動', name_ja='NAGOYA PORT WINTER ILLUMINATION（JETTY広場・名古屋港水族館正面入口階段）', name_zh='名古屋港冬日燈飾（JETTY廣場・水族館入口樓梯）', category='燈飾',
  area='名古屋港', address='愛知縣名古屋市港區港町1-7（JETTY広場）／港町1-3（名古屋港水族館正面入口階段）',
  access='地下鐵名城線名古屋港站步行約5分', hours='2026-12-04至12-25；點燈16:30–21:00（12/4點燈式18:00、約18:20點燈）', closed='期間內每日',
  phone='', price_range='鑑賞無料', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E6%B8%AF%20JETTY%E5%BA%83%E5%A0%B4%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E6%B8%AF%E5%8C%BA%E6%B8%AF%E7%94%BA1-7',
  note='今年會場同往年唔同，改喺JETTY広場加水族館正面入口樓梯，約17萬球LED。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。外部核實：nagoyaevent.com／Walkerplus（2026-12-11查）；描述欄寫12/4點燈式18:00開始，外部資料補充約18:20先點燈。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V108', main_category='活動', name_ja='きよすイルミ2026（清洲城・清洲古城跡公園周辺）', name_zh='清須燈飾2026（清洲城）', category='燈飾',
  area='清須市', address='愛知縣清須市朝日城屋敷1-1 清洲城・清洲古城跡公園周辺',
  access='JR清洲站步行約15分／名鐵新清洲站步行約15分', hours='2026-11-14至12-25；點燈17:00–21:00', closed='燈飾每日舉行；清洲城・清洲ふるさとのやかた星期一休館（祝日順延）',
  phone='', price_range='燈飾観覧無料（天主閣入場大人¥400）', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%B8%85%E6%B4%B2%E5%9F%8E%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E6%B8%85%E9%A0%88%E5%B8%82%E6%9C%9D%E6%97%A5%E5%9F%8E%E5%B1%8B%E6%95%B71-1',
  note='唔喺名古屋市內，喺愛知縣清須市。約16萬球燈飾，天主閣投影mapping係最大睇點，今年主題「信長の軌跡と、未来へ受け継がれる志」。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。外部核實：Walkerplusイルミガイド／駅探（2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V109', main_category='活動', name_ja='大名古屋クリスマスイルミネーション（大名古屋ビルヂング5F スカイガーデン）', name_zh='大名古屋聖誕燈飾（大名古屋大廈5樓Sky Garden）', category='燈飾',
  area='名古屋站', address='愛知縣名古屋市中村區名駅3-28-12 大名古屋ビルヂング5F スカイガーデン',
  access='JR名古屋站步行約1分／名鐵・近鐵名古屋站步行約3分', hours='2026-11-11至12-25；11:00–23:00（12月點燈16:30–23:00；11月17:00–23:00）', closed='荒天可能關閉Sky Garden',
  phone='', price_range='入場無料', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%93%E3%83%AB%E3%83%82%E3%83%B3%E3%82%B0%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%853-28-12',
  note='大廈開業10周年，主題「White Forest Fantasy」，10萬球以上燈飾將5樓空中花園變成白銀森林。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。外部核實：大名古屋ビルヂング官方頁／Aichi Now（2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V110', main_category='活動', name_ja='ウィンターイルミネーションin太田川2026（太田川駅前イベント広場）', name_zh='太田川冬日燈飾2026（太田川站前廣場）', category='燈飾',
  area='東海市', address='愛知縣東海市大田町後田 太田川駅前イベント広場（どんでん広場・大屋根広場）',
  access='名鐵太田川站出站即到', hours='2026-12-01至2027-01-11；點燈17:00–23:00（光與音表演每日17:00–21:00）', closed='期間內每日',
  phone='0562-32-5149（東海市観光協会，10:00–18:00，12/27–1/3除外）', price_range='入場無料', chapter_start='00:00', chapter_end='00:06',
  video_url=VIDEO11_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%A4%AA%E7%94%B0%E5%B7%9D%E9%A7%85%E5%89%8D%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E5%BA%83%E5%A0%B4%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E6%9D%B1%E6%B5%B7%E5%B8%82%E5%A4%A7%E7%94%B0%E7%94%BA%E5%BE%8C%E7%94%B0',
  note='唔喺名古屋市內，喺愛知縣東海市名鐵太田川站前。主題「Stardust Stellar Symphony」，大屋根広場有10米高象徵聖誕樹。全片6秒係一張靜態海報圖（愛知県12月イベント10選），冇旁白；活動詳情嚟自海報文字同影片描述欄，已上網核實官方／愛知縣觀光網站資料（2026-12-11查）。描述欄註明部分相片係過去舉辦時或演出イメージ，主持冇親身去。外部核實：Aichi Now／Walkerplusイルミガイド（2026-12-11查）。',
  source='Mai Travel Japan 🌸《愛知県イベント10選！クリスマスマーケット・絶景イルミ・冬花火！》（2026-11-28，0:06 Shorts）'),
 dict(venue_id='V111', main_category='活動', name_ja='名古屋クリスマスマーケット2025（久屋大通公園 エディオン久屋広場・エンゼル広場）', name_zh='名古屋聖誕市集2025（久屋大通公園）', category='聖誕市集',
  area='榮', address='愛知縣名古屋市中區榮3-65 久屋大通公園 エディオン久屋広場・エンゼル広場',
  access='地下鐵榮站13・16號出口步行5分／矢場町站6號出口步行2分（片中地圖：名古屋站乘地下鐵去榮站，成人¥210）', hours='2025-12-05至12-25（21日間）；平日16:00–21:00、土日11:00–21:00、12/24–25 14:00–21:00', closed='期間內無休（雨天照常，惡劣天氣可能縮短／中止）',
  phone='052-954-1195（事務局，會期中開催時間內，外部資料：ウォーカープラス）', price_range='入場無料（飲食・物販・遊具另計）', chapter_start='00:00', chapter_end='06:08',
  video_url=VIDEO12_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B9%85%E5%B1%8B%E5%A4%A7%E9%80%9A%E5%85%AC%E5%9C%92%20%E3%82%A8%E3%83%87%E3%82%A3%E3%82%AA%E3%83%B3%E4%B9%85%E5%B1%8B%E5%BA%83%E5%A0%B4%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843%E4%B8%81%E7%9B%AE',
  note='再訪地點：同一活動2026年版已喺資料庫（V101 名古屋聖誕市集2026，片源係6秒Shorts海報），久屋大通公園本身亦有V026、V089；今次係2025年版，另立新卡。主持初日（2025-12-05星期五）夜晚親身行晒兩個會場：エディオン久屋広場（01:44–04:23）同エンゼル広場（04:23–06:08）；2025年起由一個會場擴大到兩個會場，第11屆，過去最大規模、過去最長21日間（外部核實：フカボリトウカイ／サカエ経済新聞，2026-12-11查）。主辦東海テレビ・中日新聞。期間限定活動，2025年已完結；每年12月舉行，去之前查當年官方資料。主持冇喺片中食嘢飲嘢，飲食細項全部標未試；價錢嚟自片中餐牌親眼核實。',
  source='Nagoya Walking《【名古屋クリスマスマーケット2025】初日の夜に歩いてみた！》（2025-12-05，6:08）'),
 dict(venue_id='V112', main_category='食店', name_ja='手羽先むつみ 本店', name_zh='手羽先睦（雞翼居酒屋）本店', category='雞翼／居酒屋',
  area='榮', address='愛知縣名古屋市中區榮3-8-125',
  access='地下鐵榮站步行約5分（外部資料）', hours='15:00–翌0:00（金・土・祝前日15:00–翌1:00；外部核實Tabelog/HotPepper，2026-12-13查。片中簡介寫17:00–24:00，係舊時間）', closed='無休（外部資料）',
  phone='052-684-5577（外部資料：Tabelog/HotPepper）', price_range='手羽先3本¥580／5本¥890／8本¥1,360；ぼんぼん4本¥690（外部餐牌2026-07；片中白・黒8本¥1,360、ぼんぼん黒¥690）', chapter_start='00:36', chapter_end='06:42',
  video_url=VIDEO13_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%89%8B%E7%BE%BD%E5%85%88%E3%82%80%E3%81%A4%E3%81%BF%20%E6%9C%AC%E5%BA%97%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843-8-125',
  note='用戶指定雞翼項目所在店。昭和風小店，店面好窄、樓梯陡，主持話開門半小時（17:30）已爆滿，建議預約。Google評分4.7／Tabelog 3.58（片中字卡）。主持Chris同Anson各俾8.5分，話「超級推薦」，首選黑炸雞翼（醬油味）。人均判斷（用戶範圍：HK$500以內）：換算用片中價錢卡匯率約¥20.3=HK$1（例：¥1,360=$67hkd），HK$500≈¥10,150。片中四款雞翼合共約¥4,100（兩個人分），人均遠低於HK$500；外部預算¥2,001–3,000（HotPepper）。納入。',
  source='to-do chris《8間市區必吃餐廳！巨型拖羅Omakase 🍣 時令限定活毛蟹宴 🦀 特產松阪牛燒肉 🥩 必吃米芝蓮兩星西餐 🍽️ 昭和特色雞翼居酒屋 🍗 人氣極上青鰻魚飯 🍱》（2026-08-17，61:35）'),
 dict(venue_id='V113', main_category='食店', name_ja='とんかつジョニー', name_zh='Tonkatsu Johnny 炸豬扒', category='炸豬扒',
  area='名古屋站', address='愛知縣名古屋市中村區名駅3-25-9 堀内ビルB1F（AJI MICHI美食街）',
  access='名古屋站步行約5分（外部資料）', hours='11:00–15:00（L.O.14:30）／17:00–21:00（L.O.20:30）（外部核實Tabelog，2026-12-13查；片中字卡寫11:30–15:00，簡介寫11:00起）', closed='星期三（外部資料；片中字卡亦註明星期三定休）',
  phone='052-446-5329（外部資料：Tabelog）', price_range='ロース¥1,800起；飯（連漬物）同味噌汁另計各約¥330（外部資料）', chapter_start='34:14', chapter_end='39:54',
  video_url=VIDEO13_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%81%A8%E3%82%93%E3%81%8B%E3%81%A4%E3%82%B8%E3%83%A7%E3%83%8B%E3%83%BC%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%853-25-9',
  note='雪月花集團2024-11-02開業（主持話去年10/11月開，同外部資料吻合），唔接受訂位要排隊；主持14:00幾到、15:00落場前最後一輪，唔使排。Google 4.2／Tabelog 3.75（片中字卡）。Chris同Anson各俾8.5分，話性價比高。人均判斷（用戶範圍：HK$500以內）：換算用片中價錢卡匯率約¥20.3=HK$1（例：¥1,360=$67hkd），HK$500≈¥10,150。片中最平¥1,800／$88hkd，最貴金華豚主持話「百幾蚊港幣」；外部Tabelog預算¥2,000–2,999，人均遠低於HK$500。納入。',
  source='to-do chris《8間市區必吃餐廳！巨型拖羅Omakase 🍣 時令限定活毛蟹宴 🦀 特產松阪牛燒肉 🥩 必吃米芝蓮兩星西餐 🍽️ 昭和特色雞翼居酒屋 🍗 人氣極上青鰻魚飯 🍱》（2026-08-17，61:35）'),
 dict(venue_id='V114', main_category='食店', name_ja='タカノフルーツパーラー JR名古屋タカシマヤ店', name_zh='TAKANO 水果專門店（JR名古屋高島屋店）', category='甜品／水果',
  area='名古屋站', address='愛知縣名古屋市中村區名駅1-1-4 JR名古屋タカシマヤ4F',
  access='名古屋站直結（JR名古屋高島屋4樓）', hours='10:00–20:00（L.O.19:30）（外部核實Tabelog，2026-12-13查）', closed='不定休（跟百貨公司，外部資料）',
  phone='', price_range='水果三文治¥1,500、芭菲¥1,900起（片中價錢卡）', chapter_start='39:54', chapter_end='43:18',
  video_url=VIDEO13_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%BF%E3%82%AB%E3%83%8E%E3%83%95%E3%83%AB%E3%83%BC%E3%83%84%E3%83%91%E3%83%BC%E3%83%A9%E3%83%BC%20JR%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%82%BF%E3%82%AB%E3%82%B7%E3%83%9E%E3%83%A4%E5%BA%97',
  note='日本高級水果品牌Takano嘅咖啡店，片中唯一甜品。主持俾8分，最喜歡水果三文治。電話片中同外部搜尋未確認，留空唔估。人均判斷（用戶範圍：HK$500以內）：換算用片中價錢卡匯率約¥20.3=HK$1（例：¥1,360=$67hkd），HK$500≈¥10,150。片中四款¥1,500–1,900（$74–94hkd），外部Tabelog預算¥1,000–1,999，人均遠低於HK$500。納入。',
  source='to-do chris《8間市區必吃餐廳！巨型拖羅Omakase 🍣 時令限定活毛蟹宴 🦀 特產松阪牛燒肉 🥩 必吃米芝蓮兩星西餐 🍽️ 昭和特色雞翼居酒屋 🍗 人氣極上青鰻魚飯 🍱》（2026-08-17，61:35）'),
 dict(venue_id='V115', main_category='食店', name_ja='炭焼うな富士 本店', name_zh='炭燒富士鰻魚 本店', category='鰻魚飯',
  area='昭和區（白金）', address='愛知縣名古屋市昭和區白金1-1-4 プレザント白金1F',
  access='地下鐵鶴舞線／櫻通線御器所站步行約10分（外部資料）', hours='11:00–14:30（L.O.14:00）／17:00–20:30（L.O.20:00）（外部核實Tabelog，2026-12-13查）', closed='不定休（外部資料）',
  phone='052-881-0067（外部資料：Tabelog）', price_range='鰻魚丼¥4,910起，青鰻¥8,140（片中價錢）', chapter_start='55:05', chapter_end='61:35',
  video_url=VIDEO13_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%82%AD%E7%84%BC%E3%81%86%E3%81%AA%E5%AF%8C%E5%A3%AB%20%E6%9C%AC%E5%BA%97%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E6%98%AD%E5%92%8C%E5%8C%BA%E7%99%BD%E9%87%911-1-4',
  note='再訪地點：炭燒鰻魚富士已喺資料庫出現兩次（V006、V010），今次係本店，另立新卡。主持上網訂位11:30食，話冇預約要排好耐（門口綠色帳篷等候區）。Chris同Anson各俾8.5分，好食但未去到要山長水遠／排長龍嘅程度，有預約就啱啱好。人均判斷（用戶範圍：HK$500以內）：換算用片中價錢卡匯率約¥20.3=HK$1（例：¥1,360=$67hkd），HK$500≈¥10,150。片中四款¥4,910–8,140（$242–400hkd），最貴嗰碗都喺HK$500以內；外部Tabelog預算¥5,000–5,999。納入。',
  source='to-do chris《8間市區必吃餐廳！巨型拖羅Omakase 🍣 時令限定活毛蟹宴 🦀 特產松阪牛燒肉 🥩 必吃米芝蓮兩星西餐 🍽️ 昭和特色雞翼居酒屋 🍗 人氣極上青鰻魚飯 🍱》（2026-08-17，61:35）'),
 dict(venue_id='V116', main_category='零售', name_ja='ファミリーマート（全日本）', name_zh='FamilyMart 便利店（全日本）', category='便利店',
  area='全日本', address='全日本 FamilyMart 便利店（約16,500間，名古屋市內亦有；片中分店未確認，唔係名古屋限定）',
  access='入店去冰櫃攞沙冰杯，付款後去 FAMIMA CAFE 自助咖啡機注入牛奶製作', hours='各店不同（片中未提及；多數24小時營業，外部常識，未逐店核實）', closed='各店不同',
  phone='', price_range='GODIVA沙冰 ¥460（含稅）', chapter_start='00:00', chapter_end='00:17',
  video_url=VIDEO14_URL,
  google_maps_url='https://www.google.com/maps/search/?api=1&query=FamilyMart+%E5%90%8D%E5%8F%A4%E5%B1%8B',
  note='Instagram Reel 來源（唔係 YouTube），主持 tiffanylhyx 親身喺日本一間 FamilyMart 買同試飲，片中冇講邊間分店、邊個城市，唔好當名古屋限定；產品係全日本發售（官方新聞稿：2026-09-01 起全國約16,500間，數量限定，2026-12-13 查 PR TIMES／毎日新聞）。期間／數量限定：官方冇公佈結束日期，主持 2026-12-02 出片時仲買到，但賣晒就冇，去之前要有心理準備可能已經完咗／缺貨。資料庫已有 V025 7-11便利店（generic 分店未確認），今次係 FamilyMart，唔同連鎖，唔係再訪。',
  source='Instagram @tiffanylhyx《日本必試 GODIVA朱古力沙冰》（2026-12-02，0:17）'),
 dict(venue_id='V117', main_category='零售', name_ja='無印良品 マルエイガレリア', name_zh='無印良品 MUJI Maruei Galleria店', category='生活雜貨／護膚品', area='栄', address='愛知県名古屋市中区栄3-3-1 Maruei Galleria 2F', access='地下鉄栄駅徒歩約1分（S8出口附近）', hours='10:00–21:00', closed='未核實（去前查官網）', phone='052-211-8756', price_range='護膚品¥750–¥2,490；退稅未稅¥5,000以上', chapter_start='', chapter_end='', video_url=SOURCE15_SHOP_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81%20%E3%83%9E%E3%83%AB%E3%82%A8%E3%82%A4%E3%82%AC%E3%83%AC%E3%83%AA%E3%82%A2%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%84', note='⚠️原清單寫嘅無印良品名古屋パルコ店（名古屋パルコ西館B1F）已於2026-05-24閉店，唔好去西館B1F搵MUJI；呢間マルエイガレリア店係栄附近嘅替代店，據2026-12-14查到嘅資料係名古屋市內最大面積嘅無印良品。店內各產品存貨未逐件核實，去到先知有冇貨。退稅：同一店同一日未稅¥5,000以上先合資格；新制先俾含稅全價，出境時海關確認後先退款，可能扣手續費，記得帶護照（確實手續費同程序未核實）。來源係用戶2026-12-14文字必買清單＋官方網站／官方social media核實，唔係影片提取；個人購買數量唔入卡。2026-12-14覆核：呢間店營業中，10:00–21:00（閉店嘅係名古屋パルコ店，唔係呢間）。後備店：V118無印良品則武新町（西区則武新町3-1-17 イオンモール Nagoya Noritake Garden，10:00–21:00）、V119無印良品星ヶ丘三越（千種区星が丘元町14-14 星ヶ丘三越7F，10:00–19:00）、V120無印良品500エスカ（中村区椿町6-9 エスカ地下街，10:00–20:30，¥500為主細店，護膚清單唔好靠佢）。', source='用戶2026-12-14文字清單＋無印良品官方網站／官方Instagram・Threads核實（非影片來源）'),
 dict(venue_id='V118', main_category='零售', name_ja='無印良品 則武新町', name_zh='無印良品 MUJI 則武新町店', category='生活雜貨／護膚品', area='則武新町', address='愛知県名古屋市西区則武新町3-1-17 イオンモール Nagoya Noritake Garden', access='地下鉄亀島駅徒歩約400m', hours='10:00–21:00', closed='未核實（去前查官網）', phone='052-756-4560', price_range='護膚品¥750–¥2,490；退稅未稅¥5,000以上', chapter_start='', chapter_end='', video_url='https://www.muji.com/jp/ja/shop/detail/046650', google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81%20%E5%89%87%E6%AD%A6%E6%96%B0%E7%94%BA%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E8%A5%BF%E5%8C%BA%E5%89%87%E6%AD%A6%E6%96%B0%E7%94%BA3-1-17', note='後備店（首選V117無印良品マルエイガレリア買唔齊先嚟呢間）：同V117同一張必買清單，產品細項同價錢同V117（2026-12-14官方資料核實），呢間店各產品存貨未逐件核實，去到先知有冇貨。退稅規則同V117：同一店同一日未稅¥5,000以上先合資格；新制先俾含稅全價，出境時海關確認後先退款，可能扣手續費，記得帶護照（確實手續費同程序未核實）。來源係用戶2026-12-14要求加後備店＋官方店舖頁核實，唔係影片提取；個人購買數量唔入卡。', source='用戶2026-12-14要求加後備店＋無印良品官方店舖頁核實（非影片來源）'),
 dict(venue_id='V119', main_category='零售', name_ja='無印良品 星ヶ丘三越', name_zh='無印良品 MUJI 星ヶ丘三越店', category='生活雜貨／護膚品', area='星ヶ丘', address='愛知県名古屋市千種区星が丘元町14-14 星ヶ丘三越7F', access='地下鉄星ヶ丘駅徒歩約130m', hours='10:00–19:00', closed='未核實（去前查官網）', phone='052-781-6401', price_range='護膚品¥750–¥2,490；退稅未稅¥5,000以上', chapter_start='', chapter_end='', video_url='https://www.muji.com/jp/ja/shop/detail/061764', google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81%20%E6%98%9F%E3%83%B6%E4%B8%98%E4%B8%89%E8%B6%8A%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E5%8D%83%E7%A8%AE%E5%8C%BA%E6%98%9F%E3%81%8C%E4%B8%98%E5%85%83%E7%94%BA14-14', note='後備店（首選V117無印良品マルエイガレリア買唔齊先嚟呢間）：同V117同一張必買清單，產品細項同價錢同V117（2026-12-14官方資料核實），呢間店各產品存貨未逐件核實。⚠️舊星が丘テラス店已於2022-08-15撤退，搬到星ヶ丘三越7F，唔好去錯テラス。收19:00，早過其他店，唔好夜晚先去。退稅規則同V117：同一店同一日未稅¥5,000以上先合資格；新制先俾含稅全價，出境時海關確認後先退款，可能扣手續費，記得帶護照（確實手續費同程序未核實）。來源係用戶2026-12-14要求加後備店＋官方店舖頁核實，唔係影片提取；個人購買數量唔入卡。', source='用戶2026-12-14要求加後備店＋無印良品官方店舖頁核實（非影片來源）'),
 dict(venue_id='V120', main_category='零售', name_ja='無印良品500 エスカ', name_zh='無印良品 MUJI 500 エスカ店', category='生活雜貨', area='名古屋站', address='愛知県名古屋市中村区椿町6-9 エスカ地下街', access='名古屋駅新幹線口旁邊，約92m（エスカ地下街內）', hours='10:00–20:30', closed='未核實（去前查官網）', phone='052-459-3515', price_range='¥500以下商品為主', chapter_start='', chapter_end='', video_url='https://www.muji.com/jp/ja/shop/detail/045769', google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%84%A1%E5%8D%B0%E8%89%AF%E5%93%81500%20%E3%82%A8%E3%82%B9%E3%82%AB%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E6%A4%BF%E7%94%BA6-9', note='⚠️¥500價位為主嘅細店，護膚必買清單唔好靠呢間，所以只列旅行分裝瓶／壓縮面膜紙同咖喱包／即食湯包兩項；產品種類同存貨未核實，有冇呢啲貨都未確認，唔好專程去買清單，順路經過名古屋站先睇下。買護膚清單去首選V117無印良品マルエイガレリア，後備V118則武新町／V119星ヶ丘三越。來源係用戶2026-12-14要求加後備店＋官方店舖頁核實，唔係影片提取；個人購買數量唔入卡。', source='用戶2026-12-14要求加後備店＋無印良品官方店舖頁核實（非影片來源）'),
 dict(venue_id='V121', main_category='零售', name_ja='ディオール ジェイアール名古屋タカシマヤ店', name_zh='Dior 迪奧 JR名古屋高島屋店', category='化妝品／唇膏', area='名古屋站', address='愛知県名古屋市中村区名駅1-1-4 ジェイアール名古屋タカシマヤ3階 化粧品売場', access='名古屋駅直結', hours='10:00–20:00', closed='未核實（去前查官網）', phone='052-566-8372', price_range='唇膏¥4,950–¥6,270', chapter_start='', chapter_end='', video_url='https://www.jr-takashimaya.co.jp/floor/03/', google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A3%E3%82%AA%E3%83%BC%E3%83%AB%20%E3%82%B8%E3%82%A7%E3%82%A4%E3%82%A2%E3%83%BC%E3%83%AB%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%82%BF%E3%82%AB%E3%82%B7%E3%83%9E%E3%83%A4%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%851-1-4', note='首選專櫃：名古屋站直結，聖誕期間有Dior holiday活動。試色貼士（清單講法）：999同720要試上嘴，唔好只試上手臂；搽之前薄搽潤唇膏等1分鐘，唇邊輕印少少粉底／遮瑕中和唇色，第一層用紙巾印一印再搽第二層。呢個專櫃逐色存貨未核實，熱門色聖誕前後有機會缺貨，去到先知有冇貨。後備專櫃：V122 Dior松坂屋名古屋店（中区栄3-16-1 本館1階，10:00–20:00）、V123 Dior名古屋栄三越（中区栄3-5-1 1階化粧品売場，10:00–20:00）。來源係用戶2026-12-14文字清單＋官方／百貨店資料核實，唔係影片提取；個人資料唔入卡。', source='用戶2026-12-14文字清單＋官方／百貨店資料核實（非影片來源）'),
 dict(venue_id='V122', main_category='零售', name_ja='ディオール ビューティー 松坂屋名古屋店', name_zh='Dior 迪奧 松坂屋名古屋店', category='化妝品／唇膏', area='栄', address='愛知県名古屋市中区栄3-16-1 松坂屋名古屋店 本館1階', access='地下鉄矢場町駅徒歩約1分', hours='10:00–20:00', closed='未核實（去前查官網）', phone='', price_range='唇膏¥4,950–¥6,270', chapter_start='', chapter_end='', video_url='https://depaco.daimaru-matsuzakaya.jp/shop/pages/store-brandlist.aspx', google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A3%E3%82%AA%E3%83%BC%E3%83%AB%20%E3%83%93%E3%83%A5%E3%83%BC%E3%83%86%E3%82%A3%E3%83%BC%20%E6%9D%BE%E5%9D%82%E5%B1%8B%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%BA%97%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843-16-1', note='後備專櫃（首選V121 JR名古屋高島屋買唔齊先嚟呢間）：同V121同一張唇膏清單，產品細項同價錢同V121（2026-12-14官方資料核實）。呢個專櫃逐色存貨未核實，熱門色聖誕前後有機會缺貨，去到先知有冇貨。來源係用戶2026-12-14文字清單＋官方／百貨店資料核實，唔係影片提取；個人資料唔入卡。', source='用戶2026-12-14文字清單＋官方／百貨店資料核實（非影片來源）'),
 dict(venue_id='V123', main_category='零售', name_ja='ディオール 名古屋栄三越', name_zh='Dior 迪奧 名古屋栄三越店', category='化妝品／唇膏', area='栄', address='愛知県名古屋市中区栄3-5-1 名古屋栄三越 1階 化粧品売場', access='地下鉄栄駅徒歩約3分', hours='10:00–20:00', closed='未核實（去前查官網）', phone='052-252-1725', price_range='唇膏¥4,950–¥6,270', chapter_start='', chapter_end='', video_url='https://www.mitsukoshi.mistore.jp/nagoya/access.html', google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%87%E3%82%A3%E3%82%AA%E3%83%BC%E3%83%AB%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E6%A0%84%E4%B8%89%E8%B6%8A%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843-5-1', note='後備專櫃（首選V121 JR名古屋高島屋買唔齊先嚟呢間）：同V121同一張唇膏清單，產品細項同價錢同V121（2026-12-14官方資料核實）。營業時間跟三越地下2階～3階10:00–20:00（2026-12-14查）。呢個專櫃逐色存貨未核實，熱門色聖誕前後有機會缺貨，去到先知有冇貨。來源係用戶2026-12-14文字清單＋官方／百貨店資料核實，唔係影片提取；個人資料唔入卡。', source='用戶2026-12-14文字清單＋官方／百貨店資料核實（非影片來源）'),
 dict(venue_id='V124', main_category='景點', name_ja='名古屋城', name_zh='名古屋城', category='城郭', area='名古屋城', address='愛知県名古屋市中区本丸1-1', access='地下鉄名城線「名古屋城」駅7番出口徒歩5分', hours='9:00–16:30（本丸御殿・西の丸御蔵城宝館入場至16:00）', closed='12月29日–1月1日', phone='052-231-1700', price_range='大人¥1,000（2026-10-01起；之前¥500）', chapter_start='2:40', chapter_end='5:50', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%9F%8E%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%9C%AC%E4%B8%B81-1', note='再訪：舊卡V054/V077，合併另立新卡註明。主持遲到趕唔切慢慢睇。人均判斷：景點非食店，門票¥1,000約HK$49，HK$500內。地址/時間/票價官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V125', main_category='食店', name_ja='矢場とん 矢場町本店', name_zh='矢場味噌豬排 矢場町本店', category='味噌豬排', area='大須／矢場町', address='愛知県名古屋市中区大須3-6-18', access='地下鉄名城線「矢場町」駅4番出口徒歩5分／鶴舞線「上前津」駅9番出口徒歩5分', hours='11:00–21:00', closed='無休（年末年始除外）', phone='052-252-8810', price_range='¥1,470–2,110', chapter_start='6:00', chapter_end='7:10', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%9F%A2%E5%A0%B4%E3%81%A8%E3%82%93%20%E7%9F%A2%E5%A0%B4%E7%94%BA%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E5%A4%A7%E9%A0%883-6-18', note='分店判斷：片中豬燈籠＋其後上前津歯科医院鏡頭，推斷矢場町本店，但片中冇明言分店，未100%確認。舊卡V017（Outlet美食廣場）/V078（金鯱橫丁）唔同分店。人均：わらじとんかつ¥2,110約HK$104，HK$500內。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V126', main_category='零售', name_ja='大須商店街', name_zh='大須商店街', category='商店街', area='大須', address='愛知県名古屋市中区大須2丁目～3丁目', access='地下鉄鶴舞線「大須観音」駅2番出口徒歩3分／名城線・鶴舞線「上前津」駅徒歩2分', hours='各店不同', closed='各店不同', phone='052-261-2287（商店街連盟）', price_range='—', chapter_start='7:20', chapter_end='11:00', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%A4%A7%E9%A0%88%E5%95%86%E5%BA%97%E8%A1%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E5%A4%A7%E9%A0%882%E4%B8%81%E7%9B%AE%EF%BD%9E3%E4%B8%81%E7%9B%AE', note='再訪：舊卡V050/V069/V092。Day1同Day6（約92:00）都有逛，合併一卡，chapter以Day1為主。人均判斷：商店街非單一食店。名古屋市觀光官方核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V127', main_category='零售', name_ja='Yen=g KOMEHYO 名古屋本店', name_zh='KOMEHYO Yen=g 按重量賣二手衫', category='二手衣料量り売り', area='大須', address='愛知県名古屋市中区大須3-38-5 See-Stepビル1F', access='地下鉄鶴舞線「大須観音」駅2番出口徒歩5分／名城線「上前津」駅8番出口徒歩5分', hours='10:30–19:00', closed='不定休', phone='052-238-1488', price_range='¥1–5/g', chapter_start='8:20', chapter_end='9:30', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=Yen%3Dg%20KOMEHYO%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E5%A4%A7%E9%A0%883-38-5%20See-Step%E3%83%93%E3%83%AB1F', note='主持稱日本最大規模二手奢侈品買賣公司，屬主持講法未獨立核實。舊資料有本館7F（大須3-25-31）量り売り記錄，現官方Yen=g店為See-Stepビル1F，地址以官方現頁為準。人均判斷：零售非食店。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V128', main_category='零售', name_ja='セリア 大須店', name_zh='Seria 大須店（100円店）', category='100円ショップ', area='大須', address='愛知県名古屋市中区大須2-18-42', access='地下鉄鶴舞線「大須観音」駅2番出口徒歩4分', hours='10:00–20:00', closed='年中無休', phone='052-265-7360', price_range='¥100起', chapter_start='9:40', chapter_end='10:50', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%BB%E3%83%AA%E3%82%A2%20%E5%A4%A7%E9%A0%88%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E5%A4%A7%E9%A0%882-18-42', note='人均判斷：零售非食店。金シャチ商店街官方/Seria官方核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V129', main_category='食店', name_ja='コメダ珈琲店', name_zh='Komeda珈琲店（分店未確認）', category='喫茶店', area='名古屋市內（分店未確認）', address='分店未確認（片中見OFFICE21招牌，未能對應官方分店）', access='未確認', hours='各店不同（多為7:00起）', closed='各店不同', phone='', price_range='¥500–1,500', chapter_start='11:40', chapter_end='13:10', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%A1%E3%83%80%E7%8F%88%E7%90%B2%E5%BA%97%20%E5%88%86%E5%BA%97%E6%9C%AA%E7%A2%BA%E8%AA%8D%EF%BC%88%E7%89%87%E4%B8%AD%E8%A6%8BOFFICE21%E6%8B%9B%E7%89%8C%EF%BC%8C%E6%9C%AA%E8%83%BD%E5%B0%8D%E6%87%89%E5%AE%98%E6%96%B9%E5%88%86%E5%BA%97%EF%BC%89', note='分店未確認，唔估地址。簡介寫Koma Coffee，片中標題コメダ珈琲店/KOMEDA’S Coffee。人均：蛋糕¥500＋咖啡，約HK$50–75，HK$500內。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V130', main_category='食店', name_ja='麺家 獅子丸', name_zh='麺家獅子丸', category='拉麵', area='名古屋駅／亀島', address='愛知県名古屋市中村区亀島2-1-1', access='JR名古屋駅新幹線口徒歩5分', hours='11:00–15:00（L.O.14:30）／17:00–21:30（L.O.21:00）', closed='無休（年末年始時間變更）', phone='052-453-0440', price_range='¥1,000–1,999', chapter_start='41:40', chapter_end='42:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E9%BA%BA%E5%AE%B6%20%E7%8D%85%E5%AD%90%E4%B8%B8%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E4%BA%80%E5%B3%B62-1-1', note='人均：Tabelog予算¥1,000–1,999，約HK$49–98，HK$500內。Tabelog核實（2026-12-15查）；Tabelog聯絡電話另有050-5589-4469，店電話以052-453-0440為準。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V131', main_category='景點', name_ja='オアシス21', name_zh='綠洲21（Oasis 21）', category='立體公園／展望', area='栄', address='愛知県名古屋市東区東桜1-11-1', access='地下鉄東山線・名城線「栄」駅直結／名鉄瀬戸線「栄町」駅直結', hours='水の宇宙船10:00–21:00；物販10:00–21:00；飲食10:00–22:00', closed='店舖1月1日休、年2回臨時休業', phone='052-962-1011', price_range='免費', chapter_start='42:40', chapter_end='43:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%AA%E3%82%A2%E3%82%B7%E3%82%B921%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E6%9D%B1%E5%8C%BA%E6%9D%B1%E6%A1%9C1-11-1', note='再訪：舊卡V040/V074/V087。警告：水の宇宙船2026-11-04–2027-04-30維修封閉。人均判斷：景點免費。官方/名古屋市觀光核實（2026-12-15查）。主持冇上MIRAI TOWER，只係喺綠洲21睇塔。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V132', main_category='食店', name_ja='マクドナルド', name_zh='麥當勞（分店未確認）', category='快餐', area='名古屋市內（分店未確認）', address='分店未確認', access='未確認', hours='各店不同', closed='各店不同', phone='', price_range='¥500–1,000', chapter_start='44:20', chapter_end='45:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%9E%E3%82%AF%E3%83%89%E3%83%8A%E3%83%AB%E3%83%89%20%E5%88%86%E5%BA%97%E6%9C%AA%E7%A2%BA%E8%AA%8D', note='分店未確認，唔估地址；同V025 7-11、V116 FamilyMart一樣以通用連鎖卡處理並註明。人均：早餐約¥500–800，HK$500內。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V133', main_category='景點', name_ja='熱田神宮', name_zh='熱田神宮', category='神社', area='熱田', address='愛知県名古屋市熱田区神宮1-1-1', access='名鉄「神宮前」駅徒歩3分／地下鉄名城線「熱田神宮伝馬町」駅徒歩7分', hours='參拜自由；宝物館・草薙館9:00–16:30（入館至16:00）', closed='神宮無休；宝物館・草薙館每月指定休館及12月25–31日', phone='052-671-4151', price_range='參拜免費；草薙館大人¥500', chapter_start='46:00', chapter_end='49:20', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%86%B1%E7%94%B0%E7%A5%9E%E5%AE%AE%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E7%86%B1%E7%94%B0%E5%8C%BA%E7%A5%9E%E5%AE%AE1-1-1', note='再訪：舊卡V048/V072。人均判斷：景點，參拜免費。Aichi Now/名古屋市觀光核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V134', main_category='食店', name_ja='あつた蓬萊軒 本店', name_zh='蓬萊軒本店', category='鰻魚飯', area='熱田', address='愛知県名古屋市熱田区神戸町503', access='地下鉄名城線「熱田神宮伝馬町」駅徒歩7分', hours='11:30–14:00（L.O.）／16:30–20:30（L.O.）', closed='星期三、第2・第4星期四（祝日營業，振替休）', phone='052-671-8686', price_range='ひつまぶし¥4,950', chapter_start='49:40', chapter_end='52:00', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%81%82%E3%81%A4%E3%81%9F%E8%93%AC%E8%90%8A%E8%BB%92%20%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E7%86%B1%E7%94%B0%E5%8C%BA%E7%A5%9E%E6%88%B8%E7%94%BA503', note='再訪：舊卡V073/V081。片中提每日早上9點半派號碼牌（約45:40）。人均：ひつまぶし¥4,950÷20.3≈HK$244，HK$500內；會席¥12,100起非主持餐點，唔用嚟剔除。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V135', main_category='零售', name_ja='三井アウトレットパーク ジャズドリーム長島', name_zh='三井Outlet Park 爵士之夢長島', category='Outlet', area='長島（三重縣桑名市）', address='三重県桑名市長島町浦安368', access='名鉄バス「長島温泉」／近鉄「近鉄長島」駅轉巴士；自駕湾岸長島IC即達', hours='店舖10:00–20:00；美食廣場平日11:00–21:00、土日祝10:30–21:00', closed='不定休', phone='0594-45-8700', price_range='—', chapter_start='52:40', chapter_end='61:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B8%89%E4%BA%95%E3%82%A2%E3%82%A6%E3%83%88%E3%83%AC%E3%83%83%E3%83%88%E3%83%91%E3%83%BC%E3%82%AF%20%E3%82%B8%E3%83%A3%E3%82%BA%E3%83%89%E3%83%AA%E3%83%BC%E3%83%A0%E9%95%B7%E5%B3%B6%20%E4%B8%89%E9%87%8D%E7%9C%8C%E6%A1%91%E5%90%8D%E5%B8%82%E9%95%B7%E5%B3%B6%E7%94%BA%E6%B5%A6%E5%AE%89368', note='再訪：舊卡V021/V030/V038/V099。喺三重縣桑名市，唔係名古屋市內。人均判斷：零售非食店。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V136', main_category='景點', name_ja='なばなの里', name_zh='名花之里', category='燈飾／花園', area='長島（三重縣桑名市）', address='三重県桑名市長島町駒江漆畑270', access='近鉄「近鉄長島」駅直通巴士約10分', hours='燈飾期10:00–21:00（土日祝至22:00，入場至閉園前30分鐘）', closed='燈飾期2027-01-06–07休業', phone='0594-41-0787', price_range='入村¥2,500–3,200（時期不同，含¥1,000金券＋秋海棠溫室）', chapter_start='62:00', chapter_end='69:20', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%81%AA%E3%81%B0%E3%81%AA%E3%81%AE%E9%87%8C%20%E4%B8%89%E9%87%8D%E7%9C%8C%E6%A1%91%E5%90%8D%E5%B8%82%E9%95%B7%E5%B3%B6%E7%94%BA%E9%A7%92%E6%B1%9F%E6%BC%86%E7%95%91270', note='再訪：舊卡V023/V028/V082。喺三重縣桑名市，名古屋行程一部分照納入。人均判斷：景點，門票約HK$123–158，HK$500內；12月23–25日需日期指定票。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V137', main_category='食店', name_ja='世界の山ちゃん 錦中店', name_zh='世界山將 錦中店', category='居酒屋／手羽先', area='錦／栄', address='愛知県名古屋市中区錦3-9-16', access='地下鉄「栄」駅1番出口／「久屋大通」駅4番出口徒歩3分', hours='星期一至六17:00–翌0:15（L.O.23:30）；日祝17:00–23:15（L.O.22:30）', closed='無休（年末年始除外）', phone='052-955-3112', price_range='¥2,000–3,999', chapter_start='69:40', chapter_end='72:20', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B8%96%E7%95%8C%E3%81%AE%E5%B1%B1%E3%81%A1%E3%82%83%E3%82%93%20%E9%8C%A6%E4%B8%AD%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E9%8C%A63-9-16', note='分店由片尾招牌「錦中店」確認。舊卡V046為名古屋站東店，唔同分店。人均：Tabelog予算¥3,000–3,999，約HK$148–197，HK$500內。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V138', main_category='食店', name_ja='コーヒーハウス かこ 花車本店', name_zh='Coffee House KAKO 花車本店', category='喫茶店／モーニング', area='名古屋駅／国際センター', address='愛知県名古屋市中村区名駅5-16-17 花車ビル南館1F', access='地下鉄桜通線「国際センター」駅徒歩2分／名古屋駅徒歩5分', hours='7:00–16:30（Tabelog現行；舊資料平日7:00–19:00、土日7:00–17:00）', closed='不定休', phone='052-586-0239', price_range='¥1,000–1,999', chapter_start='73:00', chapter_end='74:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%BC%E3%83%92%E3%83%BC%E3%83%8F%E3%82%A6%E3%82%B9%20%E3%81%8B%E3%81%93%20%E8%8A%B1%E8%BB%8A%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%855-16-17%20%E8%8A%B1%E8%BB%8A%E3%83%93%E3%83%AB%E5%8D%97%E9%A4%A81F', note='分店判斷：片中餐牌シャンティールージュスペシャル飲品＋¥400，與花車本店資料吻合；柳橋店V064舊卡本身未100%確認，今次判斷花車本店（舊卡V012）再訪，仍註明非片中明言。人均約HK$49–98，HK$500內。Tabelog核實（2026-12-15查），營業時間新舊資料有出入已註明。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V139', main_category='景點', name_ja='ジブリパーク', name_zh='吉卜力公園', category='主題公園', area='長久手市', address='愛知県長久手市茨ケ廻間乙1533-1（愛・地球博記念公園内）', access='リニモ「愛・地球博記念公園」駅即達', hours='平日10:00–17:00；土日休9:00–17:00', closed='星期二（祝日改翌平日）、年末年始、維修日', phone='0570-089-154', price_range='大さんぽ券スタンダード大人¥3,300/3,800；プレミアム¥7,300/7,800', chapter_start='75:00', chapter_end='84:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%B8%E3%83%96%E3%83%AA%E3%83%91%E3%83%BC%E3%82%AF%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E9%95%B7%E4%B9%85%E6%89%8B%E5%B8%82%E8%8C%A8%E3%82%B1%E5%BB%BB%E9%96%93%E4%B9%991533-1%EF%BC%88%E6%84%9B%E3%83%BB%E5%9C%B0%E7%90%83%E5%8D%9A%E8%A8%98%E5%BF%B5%E5%85%AC%E5%9C%92%E5%86%85%EF%BC%89', note='喺長久手市，唔係名古屋市內，名古屋行程一部分照納入。全預約制，入場2個月前10日14:00開售。人均判斷：景點非食店；プレミアム¥7,800÷20.3≈HK$384，仍HK$500內。主持票種片中未明言。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V140', main_category='食店', name_ja='つけ麺 五ノ神製作所 名古屋驛麺通り店（出店終了）', name_zh='五之神製作所 名古屋驛麺通り店（已結業）', category='つけ麺', area='名古屋駅', address='愛知県名古屋市中村区名駅1-1-4 JR名古屋駅 名古屋うまいもん通り', access='JR名古屋駅構內', hours='11:00–22:00（L.O.21:30，當時）', closed='無休（當時）', phone='052-588-5517（當時）', price_range='海老つけ麺¥1,030', chapter_start='85:00', chapter_end='86:20', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%81%A4%E3%81%91%E9%BA%BA%20%E4%BA%94%E3%83%8E%E7%A5%9E%E8%A3%BD%E4%BD%9C%E6%89%80%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E9%A9%9B%E9%BA%BA%E9%80%9A%E3%82%8A%E5%BA%97%EF%BC%88%E5%87%BA%E5%BA%97%E7%B5%82%E4%BA%86%EF%BC%89%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%851-1-4%20JR%E5%90%8D%E5%8F%A4%E5%B1%8B%E9%A7%85%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%81%86%E3%81%BE%E3%81%84%E3%82%82%E3%82%93%E9%80%9A%E3%82%8A', note='警告：期間限定店已出店終了／閉店，唔好專程去。2023-11-07開業。人均當時¥1,030約HK$51，HK$500內。名古屋情報通2025-01-14更新標出店終了（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V141', main_category='食店', name_ja='磯丸水産', name_zh='磯丸水產（分店未確認）', category='海鮮居酒屋', area='栄一帶（分店未確認）', address='分店未確認（栄女子大店／栄三丁目店／プリンセス大通り店／伏見店／錦店等均有可能，唔估）', access='未確認', hours='多為24時間或深夜營業，各店不同', closed='各店不同', phone='', price_range='¥2,500–4,000', chapter_start='88:40', chapter_end='89:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%A3%AF%E4%B8%B8%E6%B0%B4%E7%94%A3%20%E5%88%86%E5%BA%97%E6%9C%AA%E7%A2%BA%E8%AA%8D%EF%BC%88%E6%A0%84%E5%A5%B3%E5%AD%90%E5%A4%A7%E5%BA%97%EF%BC%8F%E6%A0%84%E4%B8%89%E4%B8%81%E7%9B%AE%E5%BA%97%EF%BC%8F%E3%83%97%E3%83%AA%E3%83%B3%E3%82%BB%E3%82%B9%E5%A4%A7%E9%80%9A%E3%82%8A%E5%BA%97%EF%BC%8F%E4%BC%8F%E8%A6%8B%E5%BA%97%EF%BC%8F%E9%8C%A6%E5%BA%97%E7%AD%89%E5%9D%87%E6%9C%89%E5%8F%AF%E8%83%BD%EF%BC%8C%E5%94%94%E4%BC%B0%EF%BC%89', note='分店未確認，唔估地址。人均：以栄女子大店參考平均予算晝¥1,500/夜¥2,500，約HK$74–123，HK$500內。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V142', main_category='景點', name_ja='若宮八幡社', name_zh='若宮八幡社', category='神社', area='栄／大須', address='愛知県名古屋市中区栄3-35-30', access='地下鉄名城線「矢場町」駅徒歩5分／鶴舞線「大須観音」駅徒歩7分', hours='境內自由；社務所9:00–17:00', closed='無休', phone='052-241-0810', price_range='免費', chapter_start='90:40', chapter_end='91:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E8%8B%A5%E5%AE%AE%E5%85%AB%E5%B9%A1%E7%A4%BE%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843-35-30', note='人均判斷：景點免費。官方網站核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V143', main_category='食店', name_ja='鶏三和', name_zh='雞三和（分店未確認）', category='親子丼', area='栄一帶（分店未確認）', address='分店未確認（サカエチカ店：中区栄3-4-6為可能分店之一，唔估）', access='未確認', hours='サカエチカ店10:00–21:00（L.O.20:30）', closed='無休（サカエチカ店）', phone='052-253-6700（サカエチカ店）', price_range='¥1,000–1,999', chapter_start='94:20', chapter_end='95:20', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E9%B6%8F%E4%B8%89%E5%92%8C%20%E5%88%86%E5%BA%97%E6%9C%AA%E7%A2%BA%E8%AA%8D%EF%BC%88%E3%82%B5%E3%82%AB%E3%82%A8%E3%83%81%E3%82%AB%E5%BA%97%EF%BC%9A%E4%B8%AD%E5%8C%BA%E6%A0%843-4-6%E7%82%BA%E5%8F%AF%E8%83%BD%E5%88%86%E5%BA%97%E4%B9%8B%E4%B8%80%EF%BC%8C%E5%94%94%E4%BC%B0%EF%BC%89', note='分店未確認。人均：Tabelogサカエチカ店予算約¥999–1,999，HK$500內。官方/Tabelog核實（2026-12-15查）。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V144', main_category='食店', name_ja='HARBS 栄本店', name_zh='HARBS榮本店', category='蛋糕／咖啡', area='栄', address='愛知県名古屋市中区錦3-6-17 セントラルパークビル2F', access='地下鉄東山線・名城線「栄」駅徒歩3分／桜通線・名城線「久屋大通」駅徒歩3分', hours='堂食11:00–20:00（食物L.O.19:00、堂食L.O.19:30）；外帶11:00–21:00（Tabelog）', closed='不定休', phone='052-962-9810', price_range='¥1,000–1,999', chapter_start='95:40', chapter_end='97:40', video_url=VIDEO15_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=HARBS%20%E6%A0%84%E6%9C%AC%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E9%8C%A63-6-17%20%E3%82%BB%E3%83%B3%E3%83%88%E3%83%A9%E3%83%AB%E3%83%91%E3%83%BC%E3%82%AF%E3%83%93%E3%83%AB2F', note='人均：蛋糕¥1,000＋飲品約¥900，約HK$94，HK$500內。Tabelog核實（2026-12-15查）；外帶時間官方與Tabelog有出入已註明。', source='KFunCouple《行程懶人包｜必去景點｜必食名物》8IQTAp88cHM（2024-07-27）'),
 dict(venue_id='V145', main_category='食店', name_ja='HARBS 名古屋ラシック店', name_zh='HARBS名古屋Lachic店', category='蛋糕／咖啡', area='栄', address='愛知県名古屋市中区栄3-6-1 ラシック2F', access='地下鉄東山線・名城線「栄」駅徒歩約3分', hours='堂食11:00–20:00（食物L.O.17:00、堂食L.O.19:30）；外帶11:00–21:00', closed='不定休（ラシックに準ずる）', phone='052-259-6350', price_range='¥1,000–1,999', chapter_start='', chapter_end='', video_url='https://www.harbs.co.jp/shop_tokai/', google_maps_url='https://www.google.com/maps/search/?api=1&query=HARBS%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%A9%E3%82%B7%E3%83%83%E3%82%AF%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843-6-1%20%E3%83%A9%E3%82%B7%E3%83%83%E3%82%AF2F', note='後備分店（首選V144 HARBS榮本店排長龍先嚟呢間）：同V144同一招牌蛋糕，細項同價錢跟V144（片中資料，2026-12-15核實分店地址／時間／電話），呢間店當日蛋糕款同存貨未核實，去到先知。名鉄名古屋店唔加：名鉄百貨店已於2026-02-28結業。來源係用戶2026-12-15要求補市區分店＋官方／Tabelog／商場資料核實，唔係影片提取。', source='用戶2026-12-15要求補HARBS市區分店＋官方／Tabelog／商場資料核實（非影片來源）'),
 dict(venue_id='V146', main_category='食店', name_ja='HARBS 名古屋パルコ店', name_zh='HARBS名古屋PARCO店', category='蛋糕／咖啡', area='栄／矢場町', address='愛知県名古屋市中区栄3-29-1 名古屋PARCO西館1F', access='地下鉄名城線「矢場町」駅徒歩約1分', hours='11:00–20:00（L.O.19:30）', closed='不定休（名古屋パルコに準ずる）', phone='052-228-2395', price_range='¥1,000–1,999', chapter_start='', chapter_end='', video_url='https://www.harbs.co.jp/shop_tokai/', google_maps_url='https://www.google.com/maps/search/?api=1&query=HARBS%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%91%E3%83%AB%E3%82%B3%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843-29-1%20%E5%90%8D%E5%8F%A4%E5%B1%8BPARCO%E8%A5%BF%E9%A4%A81F', note='後備分店（首選V144 HARBS榮本店排長龍先嚟呢間）：同V144同一招牌蛋糕，細項同價錢跟V144（片中資料，2026-12-15核實分店地址／時間／電話），呢間店當日蛋糕款同存貨未核實，去到先知。名鉄名古屋店唔加：名鉄百貨店已於2026-02-28結業。來源係用戶2026-12-15要求補市區分店＋官方／Tabelog／商場資料核實，唔係影片提取。', source='用戶2026-12-15要求補HARBS市區分店＋官方／Tabelog／商場資料核實（非影片來源）'),
 dict(venue_id='V147', main_category='食店', name_ja='HARBS 松坂屋名古屋店', name_zh='HARBS松坂屋名古屋店', category='蛋糕／咖啡', area='栄／矢場町', address='愛知県名古屋市中区栄3-16-1 松坂屋名古屋店本館4F', access='地下鉄名城線「矢場町」駅徒歩約1分', hours='10:00–20:00（食物L.O.17:00、堂食L.O.19:30；午餐11:00–15:00）', closed='松坂屋名古屋店に準ずる', phone='050-5785-4307', price_range='¥1,000–1,999', chapter_start='', chapter_end='', video_url='https://www.harbs.co.jp/shop_tokai/', google_maps_url='https://www.google.com/maps/search/?api=1&query=HARBS%20%E6%9D%BE%E5%9D%82%E5%B1%8B%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843-16-1%20%E6%9D%BE%E5%9D%82%E5%B1%8B%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%BA%97%E6%9C%AC%E9%A4%A84F', note='後備分店（首選V144 HARBS榮本店排長龍先嚟呢間）：同V144同一招牌蛋糕，細項同價錢跟V144（片中資料，2026-12-15核實分店地址／時間／電話），呢間店當日蛋糕款同存貨未核實，去到先知。本館B1另有HARBS外帶店，堂食去4F呢間，唔好去錯。電話為松坂屋官方頁／Tabelog所載050號碼，另有來源寫052-264-3807，有出入。名鉄名古屋店唔加：名鉄百貨店已於2026-02-28結業。來源係用戶2026-12-15要求補市區分店＋官方／Tabelog／商場資料核實，唔係影片提取。', source='用戶2026-12-15要求補HARBS市區分店＋官方／Tabelog／商場資料核實（非影片來源）'),
 dict(venue_id='V148', main_category='食店', name_ja='HARBS 大名古屋ビルヂング店', name_zh='HARBS大名古屋大廈店', category='蛋糕／咖啡', area='名古屋駅', address='愛知県名古屋市中村区名駅3-28-12 大名古屋ビルヂング2F', access='名古屋駅桜通口徒歩約4分', hours='11:00–20:00（L.O.19:30）', closed='1月1日（大名古屋ビルヂングに準ずる）', phone='052-589-8271', price_range='¥1,000–1,999', chapter_start='', chapter_end='', video_url='https://www.harbs.co.jp/shop_tokai/', google_maps_url='https://www.google.com/maps/search/?api=1&query=HARBS%20%E5%A4%A7%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%93%E3%83%AB%E3%83%82%E3%83%B3%E3%82%B0%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%853-28-12%20%E5%A4%A7%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%83%93%E3%83%AB%E3%83%82%E3%83%B3%E3%82%B02F', note='後備分店（首選V144 HARBS榮本店排長龍先嚟呢間）：同V144同一招牌蛋糕，細項同價錢跟V144（片中資料，2026-12-15核實分店地址／時間／電話），呢間店當日蛋糕款同存貨未核實，去到先知。名鉄名古屋店唔加：名鉄百貨店已於2026-02-28結業。來源係用戶2026-12-15要求補市區分店＋官方／Tabelog／商場資料核實，唔係影片提取。', source='用戶2026-12-15要求補HARBS市區分店＋官方／Tabelog／商場資料核實（非影片來源）'),
 dict(venue_id='V149', main_category='食店', name_ja='HARBS タカシマヤ ゲートタワーモール店', name_zh='HARBS高島屋Gate Tower Mall店', category='蛋糕／咖啡', area='名古屋駅', address='愛知県名古屋市中村区名駅1-1-3 タカシマヤゲートタワーモール4F', access='名古屋駅直結', hours='10:00–20:00（食物L.O.17:00、堂食L.O.19:30）', closed='タカシマヤゲートタワーモールに準ずる', phone='052-566-6419', price_range='¥1,000–1,999', chapter_start='', chapter_end='', video_url='https://www.harbs.co.jp/shop_tokai/', google_maps_url='https://www.google.com/maps/search/?api=1&query=HARBS%20%E3%82%BF%E3%82%AB%E3%82%B7%E3%83%9E%E3%83%A4%20%E3%82%B2%E3%83%BC%E3%83%88%E3%82%BF%E3%83%AF%E3%83%BC%E3%83%A2%E3%83%BC%E3%83%AB%E5%BA%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%851-1-3%20%E3%82%BF%E3%82%AB%E3%82%B7%E3%83%9E%E3%83%A4%E3%82%B2%E3%83%BC%E3%83%88%E3%82%BF%E3%83%AF%E3%83%BC%E3%83%A2%E3%83%BC%E3%83%AB4F', note='後備分店（首選V144 HARBS榮本店排長龍先嚟呢間）：同V144同一招牌蛋糕，細項同價錢跟V144（片中資料，2026-12-15核實分店地址／時間／電話），呢間店當日蛋糕款同存貨未核實，去到先知。名鉄名古屋店唔加：名鉄百貨店已於2026-02-28結業。來源係用戶2026-12-15要求補市區分店＋官方／Tabelog／商場資料核實，唔係影片提取。', source='用戶2026-12-15要求補HARBS市區分店＋官方／Tabelog／商場資料核實（非影片來源）'),
 dict(venue_id='V150', main_category='食店', name_ja='HARBS JR東海高島屋テイクアウトショップ', name_zh='HARBS JR東海高島屋外帶店（只外帶）', category='蛋糕／咖啡', area='名古屋駅', address='愛知県名古屋市中村区名駅1-1-4 ジェイアール名古屋タカシマヤB1F', access='名古屋駅直結', hours='10:00–20:00（只外帶，無堂食）', closed='不定休（ジェイアール名古屋タカシマヤに準ずる）', phone='052-566-8569', price_range='¥1,000–1,999', chapter_start='', chapter_end='', video_url='https://www.harbs.co.jp/shop_tokai/', google_maps_url='https://www.google.com/maps/search/?api=1&query=HARBS%20JR%E6%9D%B1%E6%B5%B7%E9%AB%98%E5%B3%B6%E5%B1%8B%E3%83%86%E3%82%A4%E3%82%AF%E3%82%A2%E3%82%A6%E3%83%88%E3%82%B7%E3%83%A7%E3%83%83%E3%83%97%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%851-1-4%20%E3%82%B8%E3%82%A7%E3%82%A4%E3%82%A2%E3%83%BC%E3%83%AB%E5%90%8D%E5%8F%A4%E5%B1%8B%E3%82%BF%E3%82%AB%E3%82%B7%E3%83%9E%E3%83%A4B1F', note='後備分店（首選V144 HARBS榮本店排長龍先嚟呢間）：同V144同一招牌蛋糕，細項同價錢跟V144（片中資料，2026-12-15核實分店地址／時間／電話），呢間店當日蛋糕款同存貨未核實，去到先知。⚠️只外帶、無堂食座位，想坐低食蛋糕去V149ゲートタワーモール店或V148大名古屋ビルヂング店。名鉄名古屋店唔加：名鉄百貨店已於2026-02-28結業。來源係用戶2026-12-15要求補市區分店＋官方／Tabelog／商場資料核實，唔係影片提取。', source='用戶2026-12-15要求補HARBS市區分店＋官方／Tabelog／商場資料核實（非影片來源）'),
 dict(venue_id='V151', main_category='食店', name_ja='モーニング喫茶リヨン', name_zh='Morning喫茶Lyon（小倉紅豆吐司）', category='咖啡店／早餐', area='名古屋站', address='愛知縣名古屋市中村區名駅南1-24-21 三井ビル別館B1（另有來源寫名駅南1-24-30 三井ビル本館B1，地址有出入）', access='名古屋站步行約5分鐘（ミヤコ地下街）', hours='8:00–16:00（Tabelog 2026-04更新；另有來源寫8:00–18:00，有出入，出發前確認）', closed='無休（年末年始除外）', phone='052-551-3865', price_range='飲品¥450起，飲品價包一份熱壓吐司，人均約¥500（HK$500內）', chapter_start='00:34', chapter_end='02:18', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/1nqiU67jvUfCmQjW8', note='全日供應モーニング：點飲品免費揀一款熱壓吐司（6款）。開店前已有人排隊，食完出來大排長龍，主持建議開店前到。地址／關門時間來源有出入，已註明。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V152', main_category='景點', name_ja='三光稲荷神社', name_zh='三光稻荷神社（姬龜神社）', category='神社', area='犬山', address='愛知縣犬山市犬山北古券41-1', access='犬山遊園站步行約12分鐘；犬山城步行約5分鐘', hours='8:30–16:30（沿用V067資料）', closed='年間6日休（2月、6月、10月各2日）', phone='0568-61-0702', price_range='境內免費；籤未提及價錢', chapter_start='03:50', chapter_end='05:20', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/zVNuiwUJR8fyFzoFA', note='再訪：同V067同一間，另立新卡。境內有猿田彥神社、姬龜神社（求姻緣最有名）、錢洗稻荷神社。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V153', main_category='景點', name_ja='犬山城', name_zh='犬山城', category='城堡', area='犬山', address='愛知縣犬山市犬山北古券65-2', access='犬山遊園站步行約15分鐘；犬山站經城下町步行約20分鐘', hours='9:00–17:00（最後入場16:30）', closed='12月29–31日休', phone='0568-61-1711', price_range='大人¥1,000、小中學生¥200（2026-03-01改定）', chapter_start='05:20', chapter_end='05:46', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/JFc4SvFaKzxsebzj6', note='再訪：同V068同一間，另立新卡。主持用套票入場，冇上天守展望台（趕行程）。注意2027-01-04至02-28天守4樓維修。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V154', main_category='零售', name_ja='犬山城下町', name_zh='犬山城下町', category='商店街', area='犬山', address='愛知縣犬山市犬山東古券 本町通一帶', access='犬山站步行約10–20分鐘', hours='各店不同（核心約10:00–17:00）', closed='各店不同', phone='0568-61-2825（犬山市觀光協會）', price_range='免費行街；串物小食約¥250–900', chapter_start='05:46', chapter_end='11:06', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/bBGiXMo2KSpreMib6', note='再訪：同V066同一條街，另立新卡。每年辦「串物の町犬山」活動，32間店32種串物，主持今次食咗10串。以下各串物店另有獨立卡。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V155', main_category='食店', name_ja='ココトモファーム 犬山城三之丸店', name_zh='Cocotomo Farm 犬山城三之丸店', category='甜品／年輪蛋糕', area='犬山', address='愛知縣犬山市犬山北古券69-2', access='犬山城下町內', hours='10:00–17:00（星期六至18:00）', closed='年中無休', phone='0568-54-4717', price_range='串物未提及價錢，人均HK$500內', chapter_start='06:05', chapter_end='06:29', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/FrmaHGCwRVsACAtV6', note='生米粉年輪蛋糕專門店，可內用、有免費茶。片中只講Cocotomo FARM，分店推斷三之丸店（有cafe可內用同片中吻合），未明言。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V156', main_category='食店', name_ja='甘味処あっぱれ本舗', name_zh='甘味處Appare本舖', category='串物小食', area='犬山', address='愛知縣犬山市犬山北古券7（犬山本丸スクエア內）', access='犬山城下町內', hours='平日10:30–17:00、週末假日10:00–17:00', closed='無休', phone='0568-55-2244', price_range='未提及價錢，人均HK$500內', chapter_start='06:29', chapter_end='06:48', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/HPxkSCZmAEkox3kcA', note='', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V157', main_category='食店', name_ja='うし若丸 本丸店', name_zh='牛若丸 本丸店', category='串物小食', area='犬山', address='愛知縣犬山市犬山北古券7（本丸スクエア）', access='犬山城下町內', hours='10:00–17:30', closed='星期五休（假日營業）', phone='未確認', price_range='未提及價錢，人均HK$500內', chapter_start='06:48', chapter_end='07:09', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/aW1cT4HR1VmwsFtKA', note='另有本店（西古券21-2 森のマルシェ內）。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V158', main_category='食店', name_ja='特選塩', name_zh='特選鹽（牛舌串攤）', category='串物小食', area='犬山', address='犬山城下町內（うし若丸路口，片中簡介咁寫；確實地址未確認）', access='犬山城下町內', hours='未確認', closed='未確認', phone='未確認', price_range='牛舌串¥550，人均HK$500內', chapter_start='07:09', chapter_end='07:40', video_url=VIDEO16_URL, note='網上搵唔到獨立店舖資料，可能係期間限定攤位，去到先確認仲喺唔喺度。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V159', main_category='食店', name_ja='香味茶寮 壽俵屋 犬山井上邸', name_zh='壽俵屋 犬山井上邸', category='串物／漬物', area='犬山', address='愛知縣犬山市大字犬山字西古券6', access='犬山城下町內', hours='10:00–17:00（另有來源10:00–16:30）', closed='年中無休', phone='0568-62-7722', price_range='醤油おこげ串外部參考¥250（2026-06資料），人均HK$500內', chapter_start='07:40', chapter_end='08:07', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/VHuiEfqJYefs4vH38', note='老舗漬物店（守口漬、奈良漬）。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V160', main_category='食店', name_ja='クシカツとなまる', name_zh='串炸Tonamaru', category='串物小食', area='犬山', address='愛知縣犬山市犬山西古券12-1', access='犬山城下町內', hours='10:30–17:00', closed='年中無休', phone='未確認', price_range='未提及價錢，人均HK$500內', chapter_start='08:07', chapter_end='08:52', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/sUBxdXS6Jr5nW3VW9', note='', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V161', main_category='食店', name_ja='飛騨牛すき焼き串 蘭丸', name_zh='蘭丸（飛驒牛串）', category='串物小食', area='犬山', address='犬山城下町內（肉兵衛隔籬，東古券675一帶；確實門牌未確認）', access='犬山城步行約5分鐘', hours='10:00–17:00', closed='年中無休', phone='未確認', price_range='未提及價錢（外部相片見¥900餐牌，未核實），人均HK$500內', chapter_start='08:52', chapter_end='09:21', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/vsHemSVaduu13c7H8', note='姊妹店肉兵衛（飛驒牛炙壽司）喺隔籬，片中冇食。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V162', main_category='食店', name_ja='りんご専門店アエリ', name_zh='蘋果專門店AERI', category='甜品／蘋果糖葫蘆', area='犬山', address='愛知縣犬山市犬山東古券673-2', access='犬山站步行約10分鐘', hours='10:00–17:00', closed='不定休（有來源寫星期三休，有出入）', phone='未確認', price_range='りんご飴プレーン外部參考¥600（2024資料），人均HK$500內', chapter_start='09:21', chapter_end='09:51', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/attBrzwwn2xkQL75A', note='', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V163', main_category='食店', name_ja='むすび茶屋', name_zh='Musubi茶屋', category='咖啡店／甜品', area='犬山', address='愛知縣犬山市大字犬山字西古券24', access='犬山站西口步行約13分鐘', hours='10:00–17:00', closed='星期二休（假日營業；Tabelog 2026-06更新寫每日營業，有出入）', phone='0568-48-7870', price_range='未提及價錢，人均HK$500內', chapter_start='09:51', chapter_end='10:16', video_url=VIDEO16_URL, note='', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V164', main_category='食店', name_ja='伊勢屋砂おろし', name_zh='伊勢屋砂卸', category='串物／蒟蒻', area='犬山', address='愛知縣犬山市犬山東古券58', access='犬山城下町內', hours='10:00–17:00', closed='未確認', phone='0568-61-5502', price_range='未提及價錢，人均HK$500內', chapter_start='10:16', chapter_end='11:06', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/YX4Goq2vEikeMibb8', note='老爺爺熱情招待。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V165', main_category='食店', name_ja='ひつまぶし花岡', name_zh='鰻魚飯花岡', category='鰻魚飯', area='榮', address='愛知縣名古屋市中區榮3-8-115 サンリツノースビル2F', access='榮站步行約5分鐘；MARUZEN旁巷入到中段左邊上2樓（片中指路）', hours='11:00–16:00（L.O.15:00）、18:00–22:00（L.O.21:00）', closed='無休', phone='052-252-2733', price_range='人均¥3,000–5,000（約HK$150–250，HK$500內）；現金付款（食評提及）', chapter_start='11:06', chapter_end='13:34', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/miNXWz1kYGs9UeSAA', note='開店前已多人排，主持等咗1小時；有食評等2.5小時。建議提早登記。菜單有中文。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V166', main_category='景點', name_ja='ミッドランドスクエア スカイプロムナード', name_zh='Sky Promenade空中展望台', category='展望台／夜景', area='名古屋站', address='愛知縣名古屋市中村區名駅4-7-1 ミッドランドスクエア オフィス棟44–46F（42F入場）', access='名古屋站旁，Midland Square Office Tower電梯上42樓買票', hours='11:00–22:00（最後入場21:30）；8月至22:30；12月31日11:00–18:00', closed='年中無休（惡劣天氣可能關閉）', phone='未確認', price_range='大人平日¥1,000、週末假日¥1,200（2026-04改價；片中2023年¥1,000）', chapter_start='13:34', chapter_end='14:33', video_url=VIDEO16_URL, google_maps_url='https://maps.app.goo.gl/F36f6aZ6rar4GT1M6', note='中部最高樓（247m）半露天兩層迴廊展望台，45樓有吧台座位區。', source='雙人徐 Double Xu《【日本名古屋自由行Day4】犬山城＋爆排一小時鰻魚飯五吃＋百萬夜景》2024-01-25（2023年12月旅程）'),
 dict(venue_id='V167', main_category='其他', name_ja='名古屋市営地下鉄 一日乗車券・24時間券', name_zh='名古屋地鐵一日券／24小時券', category='交通票券', area='名古屋市', address='名古屋市營地下鐵各站自動售票機／站長室', access='地下鐵全線（東山・名城・名港・鶴舞・櫻通・上飯田線）', hours='始發至終發（24時間券由首次入閘起計24小時）', closed='無', phone='未提及', price_range='大人¥620–870（視券種）', chapter_start='02:05', chapter_end='02:27', video_url=VIDEO17_URL, note='主持推介買地鐵一日券（片中¥760）。現行價2026-12-15名古屋市交通局官方核實：地下鐵全線24時間券大人¥760／小童¥380；巴士・地下鐵全線一日券¥870／¥430；ドニチエコきっぷ（週六日・假日・每月8日）¥620／¥310。單程¥210–340，搭3程以上大致回本；出示票券部分景點門票有折扣。2026-12-26（六）・27（日）可用ドニチエコきっぷ最平。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V168', main_category='零售', name_ja='柳橋中央市場', name_zh='柳橋中央市場', category='市場／美食', area='名古屋站', address='愛知縣名古屋市中村區名駅4-15-2（另有來源寫名駅4-11-3）', access='名古屋站步行約5分鐘；國際中心站步行約3分鐘', hours='物販早朝–10:00頃；飲食店各店不同（早朝–22:00頃）', closed='日曜・祝日休市，水曜不定休', phone='未提及', price_range='入場免費；飲食各店不同', chapter_start='04:41', chapter_end='04:46', video_url=VIDEO17_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%9F%B3%E6%A9%8B%E4%B8%AD%E5%A4%AE%E5%B8%82%E5%A0%B4%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E6%9D%91%E5%8C%BA%E5%90%8D%E9%A7%854-15-2', note='主持稱「全日本最大的中央市場」（誇張講法，實際係名古屋站旁民間食品批發市場，百年歷史）。片中只有地圖無實景。V016地魚食堂喺呢度。2026-12-27（日）休市，12-24至26朝早去較好。地址門牌來源有出入已註明。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V169', main_category='景點', name_ja='コニカミノルタプラネタリウム満天 NAGOYA', name_zh='Konica Minolta天文館 滿天NAGOYA', category='天文館', area='龜島／則武新町', address='愛知縣名古屋市西區則武新町3-1-17 AEON Mall Nagoya Noritake Garden 3F', access='龜島站2號出口步行約6分鐘；名古屋站步行約12分鐘', hours='10:00–21:00', closed='無定休（作品更換・維修臨時休館有）', phone='052-526-1780', price_range='一般席大人¥1,600起（網上價）', chapter_start='04:49', chapter_end='04:55', video_url=VIDEO17_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%82%B3%E3%83%8B%E3%82%AB%E3%83%9F%E3%83%8E%E3%83%AB%E3%82%BF%E3%83%97%E3%83%A9%E3%83%8D%E3%82%BF%E3%83%AA%E3%82%A6%E3%83%A0%E6%BA%80%E5%A4%A9NAGOYA', note='主持話龜島站有「躺著也可以享受日本星空」嘅天文館。片中只有地圖無實景。2026-11-12至12-25有Illumination Welcome Dome，啱聖誕行程。AEON Mall本身已有V080卡，呢張係天文館。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V170', main_category='景點', name_ja='白川公園（名古屋市科学館・名古屋市美術館）', name_zh='白川公園（名古屋市科學館・美術館）', category='公園／博物館', area='伏見', address='愛知縣名古屋市中區榮2-17-1（科學館）／榮2-17-25（美術館），白川公園內', access='伏見站步行約5分鐘', hours='科學館9:30–17:00（最後入館16:30）；美術館9:30–17:00（週五至20:00）', closed='週一休（假日順延）；科學館每月第3週五休；12/29–1/3休', phone='未提及', price_range='公園免費；科學館展示+天象儀¥1,000；美術館常設¥450', chapter_start='04:55', chapter_end='05:08', video_url=VIDEO17_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E7%99%BD%E5%B7%9D%E5%85%AC%E5%9C%92%20%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E7%A7%91%E5%AD%A6%E9%A4%A8', note='近伏見酒店，散步順路。科學館有全球最大級天象儀（主持講法）。2026-10-01起改價：展示+天象儀大人¥1,000、展示のみ¥500。2026-12-28（週一）兩館休，12-24至27開。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V171', main_category='景點', name_ja='東山動植物園・東山スカイタワー', name_zh='東山動植物園・東山天空塔', category='動物園／植物園／展望台', area='東山公園', address='愛知縣名古屋市千種區東山元町3-70', access='東山公園站步行約3分鐘', hours='動植物園9:00–16:50（入園至16:30）；天空塔9:00–21:30（入館至21:00）', closed='週一休（假日順延）；12/29–1/1休', phone='未提及', price_range='動植物園大人¥800；天空塔¥300；共通券¥880', chapter_start='05:22', chapter_end='05:39', video_url=VIDEO17_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E6%9D%B1%E5%B1%B1%E5%8B%95%E6%A4%8D%E7%89%A9%E5%9C%92%20%E5%90%8D%E5%8F%A4%E5%B1%8B', note='主持：450種動物、植物園1000棵櫻花迴廊（12月無櫻花）、天空塔日本夜景100選。2026-10-01起入園¥500改¥800。2026-12-28週一休。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V172', main_category='食店', name_ja='飛騨牛一頭家 馬喰一代 名古屋 栄', name_zh='馬喰一代 名古屋榮店（飛驒牛）', category='飛驒牛／燒肉', area='榮', address='愛知縣名古屋市中區錦3-24-17 BINO榮5F', access='榮站步行約3分鐘', hours='午市11:30–15:00；晚市15:00–23:00（L.O.22:00）', closed='12/31・1/1休（其餘無休）', phone='未提及', price_range='午市約¥3,000–3,500；晚市套餐¥7,000–13,200（部分超HK$500）', chapter_start='06:29', chapter_end='06:38', video_url=VIDEO17_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E9%A3%9B%E9%A8%A8%E7%89%9B%E4%B8%80%E9%A0%AD%E5%AE%B6%20%E9%A6%AC%E5%96%B0%E4%B8%80%E4%BB%A3%20%E5%90%8D%E5%8F%A4%E5%B1%8B%20%E6%A0%84', note='主持喺榮商圈提及「飛驒牛專門店馬喰一代」，無講邊間分店；按榮商圈語境入榮店（特選雌牛專門店），分店屬推斷。另有名駅WEST（しゃぶすき）同EAST。午市人均HK$500內，晚市高級套餐可超門檻，訂位時留意。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V173', main_category='景點', name_ja='徳川園・徳川美術館', name_zh='德川園・德川美術館', category='庭園／美術館', area='大曾根', address='愛知縣名古屋市東區德川町1001', access='大曾根站步行約10–15分鐘；巴士「德川園・德川美術館・蓬左文庫」站步行約1分鐘', hours='庭園9:30–17:30（入園至17:00）；美術館10:00–17:00（入館至16:30）', closed='週一休（假日順延）；庭園12/29–1/1休；美術館2026-12-14至2027-01-04休館', phone='未提及', price_range='庭園¥300；美術館¥1,600–2,000', chapter_start='06:48', chapter_end='06:59', video_url=VIDEO17_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%BE%B3%E5%B7%9D%E5%9C%92%20%E5%BE%B3%E5%B7%9D%E7%BE%8E%E8%A1%93%E9%A4%A8%20%E5%90%8D%E5%8F%A4%E5%B1%8B', note='江戶大名庭園，有花有景。⚠️德川美術館2026-12-14至2027-01-04休館，聖誕行程去唔到美術館，只去到庭園；庭園12-28週一休、12-29起休，即12-24至27先開。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V174', main_category='景點', name_ja='名古屋港水族館', name_zh='名古屋港水族館', category='水族館', area='名古屋港', address='愛知縣名古屋市港區港町1-3', access='名古屋港站步行約5分鐘', hours='9:30–17:30；冬季（12月–3月中）9:30–17:00，入館至閉館前1小時', closed='週一休（假日順延；年末年始・春假等期間開館）', phone='未提及', price_range='大人・高校生¥2,030；小中學生¥1,010', chapter_start='07:50', chapter_end='08:10', video_url=VIDEO17_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E5%90%8D%E5%8F%A4%E5%B1%8B%E6%B8%AF%E6%B0%B4%E6%97%8F%E9%A4%A8', note='主持稱超大型水族館，適合一家大細。2026-12-22至2027-01-11期間每日開館。持當日一日券／ドニチエコ出示大人¥1,830。附近有港口塔展望室・海洋博物館・南極觀測船富士號（2026-08-01至11-30休館，12-01重開）。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V175', main_category='景點', name_ja='リニア・鉄道館', name_zh='磁浮・鐵道館', category='鐵道博物館', area='金城埠頭', address='愛知縣名古屋市港區金城埠頭3-2-2', access='青波線金城埠頭站步行約2分鐘（名古屋站約24分鐘）', hours='10:00–17:30（最後入館17:00）', closed='週二休（假日順延）；12/28–1/1休', phone='052-389-6100', price_range='大人¥1,200；小中高生¥500', chapter_start='09:33', chapter_end='09:49', video_url=VIDEO17_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E3%83%AA%E3%83%8B%E3%82%A2%E3%83%BB%E9%89%84%E9%81%93%E9%A4%A8%20%E5%90%8D%E5%8F%A4%E5%B1%8B', note='JR東海鐵道博物館，實物車輛同大型鐵道模型。2026-12-28起年末休館，12-24至27開（12-22週二休已過）。同區Legoland未入卡（見剔除清單）。', source='Ivan Siu 蕭文諾《名古屋極限懶人包｜玩轉55個必去景點【名古屋自由行 EP6】》2024-10-26（清單式介紹，非實地再訪；只入未有卡新地點）'),
 dict(venue_id='V176', main_category='活動', name_ja='名古屋クリスマスマーケット2026（久屋大通公園 エディオン久屋広場・エンゼル広場）', name_zh='名古屋聖誕市集2026（久屋大通公園・開幕首日實拍）', category='聖誕市集', area='榮', address='愛知縣名古屋市中區榮3-65 久屋大通公園 エディオン久屋広場・エンゼル広場', access='地下鐵矢場町站6號出口步行2分／榮站13・16號出口步行5分', hours='2026-12-04至12-25（22日間）；平日16:00–21:00、土日11:00–21:00、12/24–25 14:00–21:00', closed='期間內無休（惡劣天氣可能縮短／中止）', phone='052-954-1195（事務局，會期中開催時間內）', price_range='入場無料（飲食・物販・遊具另計）', chapter_start='00:00', chapter_end='01:38', video_url=VIDEO18_URL, google_maps_url='https://www.google.com/maps/search/?api=1&query=%E4%B9%85%E5%B1%8B%E5%A4%A7%E9%80%9A%E5%85%AC%E5%9C%92%20%E3%82%A8%E3%83%87%E3%82%A3%E3%82%AA%E3%83%B3%E4%B9%85%E5%B1%8B%E5%BA%83%E5%A0%B4%20%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%90%8D%E5%8F%A4%E5%B1%8B%E5%B8%82%E4%B8%AD%E5%8C%BA%E6%A0%843%E4%B8%81%E7%9B%AE', note='再訪新卡：同V111名古屋聖誕市集2025同一活動唔同年份，另立新卡；V101係2026版海報卡（主持冇親身去），今次係2026-12-04開幕首日夜晚航拍實況。第12屆，主辦東海テレビ・中日新聞；2026年共17店舗（エディオン久屋広場12、エンゼル広場5，其中飲食12間），外部核實2026-12-21查。全片航拍無旁白無近鏡，攤檔食物同價錢片中睇唔到，唔估；飲食參考睇V111細項同之後東海電視報導片。行程12/24–25 14:00開，12/25最後一日。', source='PSP《名古屋クリスマスマーケット2026\u3000初日12/4》（2026-12-05，1:38）＋官方資料核實期間／時間／攤檔數（2026-12-21查）'),
]

# detail: venue, dish_ja, dish_zh, type, price_jpy(int or ''), price_note, verdict, ts, quote, frame_src, note
# optional 12th element: tried_by_host ("否" when the host did NOT try it; default "是")
DETAILS = [
 ("V001","モーニングセット4号","早餐套餐4號（最人氣）","主食",1100,"外部參考：Complete Morning Set ¥1,100（食評）；片中未提價錢","推薦","03:29","我們今天選的就是它的4號 最人氣的","V001_toast","麵包可選圓麵包或經典吐司，配指定飲品。"),
 ("V001","小倉あんバタートースト","小倉紅豆奶油吐司","主食","","片中未提價錢","必點／大推","04:54","小倉紅豆奶油 絕對必吃吧","V001_toast","紅豆不會太甜，吃得到紅豆本身；用鮮奶油而非一般黃色牛油，吐司柔軟。主持稱「完全就是代表名古屋精神的一道早餐」。"),
 ("V001","きなこバタートースト＋NISSEIきなこアイス","黃豆粉牛油吐司＋黃豆粉冰淇淋","主食／甜品","","片中未提價錢","必點","04:00","黃豆醬搭這個吐司 超級好吃的 必點","V001_icecream","黃豆粉醬有花生顆粒般口感，配奶味冰淇淋；網友推薦加在吐司上食。"),
 ("V001","深煎りブレンドコーヒー（アイス）","深煎冰美式咖啡（啤酒杯升級）","飲品",550,"外部參考：冰咖啡¥550（食評）；啤酒杯加價金額片中未提","推薦","04:33","它這個咖啡味就是直衝腦袋的這種 整個人都醒了","V001_coffee","正常杯加少許錢可升級啤酒杯份量；另有熱咖啡。"),
 ("V002","どて焼き盛り合わせ","八丁味噌關東煮盛合","主食／小食",1320,"外部參考：tabemaro ¥1,320（2025年11月資料）","非常值得推薦","06:01","我就點了他的一個 盛り合わせ 裡面有這個牛筋 然後還有這是丸子嗎（是芋頭） 然後蘿蔔 蒟蒻 豆腐跟蛋","V002_oden","牛筋、芋頭、蘿蔔、蒟蒻、豆腐、蛋共6款。八丁味噌香濃，甜中帶厚度，牛筋滷得烏黑入味。"),
 ("V002","味噌串カツ","紅味噌炸串","小食",150,"外部參考：¥150/本（舊食記）；片中未提價錢","推薦","07:24","它其實也有 一個很有特色的一品 就是這個炸串 但是外面也是 充滿了這個紅味噌的醬 超級黑","V002_kushikatsu","豬肉炸串淋滿熱紅味噌醬，外皮仍脆，豬肉內裡粉紅、好咬。"),
 ("V002","どてオムライス","味噌牛筋蛋包飯","主食",800,"外部參考：¥800（舊食記）；片中未提價錢","必點（每客最後一定會點）","07:48","這個是它們家 就是聽說每個客人 最後一定會點的一個 然後上面放滿了牛筋","V002_beeftendon","牛筋味噌煮放上蛋包飯（どてめし加蛋包），片中截圖見黃色蛋包上鋪滿牛筋。另有細版どてめし。"),
 ("V003","のり天 味噌かつ味","海苔天婦羅・味噌豬排味零食","手信", "","片中未提價錢","推薦購買","09:24","它其實也是在這個 Aeon Maxvalu裡面可以買到 那我覺得這個也是 很有當地的特色","V003_souv1","大包裝，真材實料，適合送辦公室同事。"),
 ("V003","小倉トースト風クッキー","小倉吐司風夾心餅乾","手信","","片中未提價錢","推薦購買","09:48","它的外形長得會有點像 北海道的白色戀人 但中間的那一層呢","V003_souv2","外形似白色戀人，中間夾層帶小倉吐司風味；想念名古屋吐司早餐可帶返去回味。品牌未能從字幕確認。"),
 ("V003","台湾ラーメン味カシューナッツ","台灣拉麵味腰果","手信","","片中未提價錢","推薦購買","10:03","這個就是台灣拉麵 它這個做成這樣子的腰果 然後外面裹滿 這個台灣拉麵的這個粉嗎 我覺得這個也是很涮嘴","V003_cashew","外面裹滿台灣拉麵味粉，涮嘴，適合下酒。"),
 ("V003","名古屋ないろ","名古屋ないろ（外郎糕包紅豆餡）","手信","","片中未提價錢","推薦購買","10:28","那它其實吃起來呢 就是有點QQ的 介於這個 羊羹跟麻糬中間的口味","V003_souv3","外郎糕（ういろ）名古屋版，內包一層紅豆餡，一口大小、顏色繽紛，包裝可愛，送禮體面。"),
 ("V004","わんこ手羽先","無限續手羽先（わんこ手羽先）","主食／小食",99,"片中口述¥99/隻；現時HotPepper列¥108/隻含稅（2026年4月更新），以店內為準","推薦","12:54","它們家最有特色就是這個 手羽先","V004_tebasaki","烤非炸，金黃色。7種香料＋醬料醃製再烤，輕輕一撕即落。先講明上幾隻，STOP牌未立起會一直補上，最後按隻數計錢。主持挑戰20隻。"),
 ("V004","鶏皮の酢漬け・低温鶏料理","醋醃雞皮／低溫雞內臟","小食","","片中未提價錢","老闆推薦","14:48","雞皮這個我就愛了 而且它好像是醋醃過的雞皮 也是這邊老闆很推薦的","V004_chicken2","除手羽先外，另有雞皮、雞冠等內臟雞料理，低溫烹調後看似生、實已熟，QQ口感；醋醃雞皮清爽又脆。"),
 ("V004","地鶏鶏白湯きしめん","地雞雞白湯寬烏龍麵（きしめん）","主食","","片中未提價錢","推薦（主持稱比拉麵更喜歡）","15:13","這個是來到名古屋呢 必吃的這種非常有特色的 寬的烏龍麵","V004_kishimen2","用地雞熬的濃郁雞白湯，寬麵Q彈，符合台灣人口味；主持稱續攤飲酒後喝熱湯很讚、有解酒感覺。"),
 ("V005","黒トリュフのコロッケ","黑松露馬鈴薯可樂餅","前菜／小食","","片中未提價錢","Threads友必點","17:02","我覺得那個馬鈴薯 也是那種有口感的 然後再加上它的那個黑松露 真的是放的非常得多欸","V005_croquette","馬鈴薯有顆粒口感，黑松露放得很多；庶民可樂餅做得優雅。"),
 ("V005","フィレとロースの低温カツレツDUO","菲力×里肌低溫炸豬排拼盤（DUO定食）","主食",3080,"外部參考：DUO定食¥3,080（2026年9月食記）","推薦（主持稱「升天」）","17:44","它們家這邊呢 最特別的就是可以點 像這樣子的食べ比べ（品嚐比較）","V005_tonkatsu","方形菲力產地鹿兒島、長形里肌產地山形（片中口述）。法式低溫調理，肉仍粉紅，外脆內軟嫩；菲力極軟嫩，里肌油脂香較濃。附飯、赤味噌湯、香物、雪葩。"),
 ("V006","上ひつまぶし","上鰻魚飯三吃（青鰻）","主食",5640,"外部參考：本店上ひつまぶし¥5,640（2026年10月食記）；片中未提價錢","推薦","20:09","那名古屋的鰻魚飯三吃 有非常多的名店 那最有名的我覺得 大家應該都有聽過蓬萊軒 它也算是必比登推薦 那我們今天呢 也是必比登推薦的叫做 炭焼うな富士","V006_hitsumabushi","青鰻比一般大三成以上、特別厚實，外脆內軟、油脂豐富，醬汁濃郁帶炭香。三吃：1原味、2加蔥＋芥末藥味、3加出汁茶泡飯。"),
 ("V006","肝焼き","鰻肝燒","小食",1750,"外部參考：肝焼き¥1,750（2026年10月食記）；片中未提價錢","好吃","21:46","啊 忘記吃這個肝了耶 哇 看起來太好吃了","V006_liver2","青鰻肝特別大顆，口感像雞心，無豬肝般生腥味。截圖為鰻魚飯三吃木碗，右上方見鰻肝。"),
 ("V006","うなぎの枕","鰻魚枕（醬燒＋白燒鰻魚）","主食／小食",4090,"外部參考：Uber Eats名駅店「うなぎの枕（蒲焼き）」¥4,090；片中未提價錢","推薦（配地酒）","22:08","鰻魚飯三吃之外 也可以點它這樣子的單品 一次就可以吃到 這種醬燒的鰻魚 跟白燒鰻魚","V006_unagi2","一次吃到醬燒及白燒鰻魚。下層口感扎實似魚板、上層鬆軟帶炭香；白燒醬味較淡，適合配酒。"),
 ("V006","地酒（お猪口を選べる）","當地清酒（自選酒杯）","飲品","","片中未提價錢","推薦","22:39","下酒菜單品一定要 配它這邊其實有很多 當地的地酒可以點","V006_sake","可自己挑喜歡的杯子裝酒喝。"),
 ("V007","かっぽ酒（二合）","冰竹筒清酒（二合）","飲品",880,"外部參考：かっぽ酒二合¥880（舊食記）；片中未提價錢","好喝／推薦","24:21","這裡的招牌就是這個 它是冰杯欸 竹筒杯 然後還會冒這個乾冰","V007_sake","竹筒杯冰鎮後冒乾冰，清酒清爽、帶淡淡竹香。"),
 ("V007","果実ハイ","果實Highball（奇異果）","飲品","","片中未提價錢","推薦（適合女生）","25:37","點了這個 它們家的果實ハイ 裡面有這樣子的","V007_highball2","整顆奇異果完整放入，果肉甜，酒精味不濃，主持稱「超級妹酒的感覺」。"),
 ("V007","トン足（煮込み）","燉豬腳","主食／小食","","片中未提價錢","最人氣／推薦","26:02","看看這是什麼 熟悉的豬腳欸 但是聞起來是 日本料理的味道 這一道料理叫做燉豬腳","V007_trotter2","老闆稱店內最人氣。一咬即化，膠質融化在口中，汁帶淡淡醬汁甜味、不會太甜。"),
 ("V007","ダチョウ刺し","鴕鳥肉刺身","小食","","片中未提價錢","試過，但不會特別再點","26:44","那我呢 今天就是要來幫大家嘗鮮 它的這個非常unique的菜單 這個呢就是鴕鳥肉","V007_ostrich2","生鴕鳥肉刺身，片中畫面字幕「ダチョウ刺し」。主持稱吃起來似福岡生雞肉，比生牛肉、生馬肉無特殊香氣，不會特別去點。"),
 ("V008","台湾ラーメン","台灣拉麵","主食",890,"片中餐牌截圖：台湾ラーメン ¥890（名駅店）","推薦（連台灣人都被征服）","28:35","台灣拉麵實在是在名古屋太紅了","V008_ramen","辣度可選（普通／大辣，辣愈多加價愈多），麵體為普通麵（ふつう麺，似黃油麵）。湯頭辣豆瓣味、蒜味重，與辣醬完全融合。"),
 ("V008","チャーシュー（巨大滷肉）","巨型滷肉／控肉","主食／配料",650,"片中口述：單點一條¥650","推薦","28:59","請問一下這個肉是怎麼回事 哇 等一下 它一夾就斷","V008_pork","台灣拉麵上的巨型滷肉，一夾即斷，超軟不油膩；肥肉部分軟、瘦肉部分因滷得久偏硬。主持稱如在台灣賣控肉飯便當會天天光顧。"),
 ("V009","季節のパフェ（メロン）","當季芭菲（哈密瓜）","甜品","","片中未提價錢","推薦","31:28","不但有這個 下午茶的這個拼盤可以點之外 也有像我們這樣子的","V009_parfait","按季節水果製作，片中為哈密瓜＋芝士冰淇淋，哈密瓜清爽。深夜時段亦可點。"),
 ("V009","季節果実とブラータチーズの生ハム仕立て","季節水果＋生火腿＋布拉塔芝士","前菜／小食",1800,"外部參考：HotPepper ¥1,800含稅","絕對好吃／推薦","32:07","這個呢 就是我們的季節水果 搭上生火腿 跟這個布拉塔起司","V009_burrata","布拉塔芝士切開流心，配哈密瓜及生火腿，絕配。主持推薦來日本點季節性水果菜式。"),
 ("V010","うなぎ玉子焼き","鰻魚玉子燒","前菜／小食","","片中未提價錢","好吃，但主持未完全信服鰻魚配蛋組合","02:15","For the appetizer, I had the Unagi Tamagoyaki (eel omelet)","V010_tamago","絲滑鬆軟、濃高湯味；主持稱仍未參透鰻魚同蛋的「化學作用」。"),
 ("V010","上ひつまぶし","上鰻魚飯三吃（青鰻）","主食",5640,"外部參考：本店上ひつまぶし¥5,640（2026年10月食記）；片中只講全餐連啤酒約¥10,000，未提單價","推薦／MVP","02:32","Then came the highlight: the Superior Hitsumabushi (Eel Three Ways)","V010_hitsumabushi","整條青鰻燒至金黃、外脆內軟、魚油豐富，附大量鰻肝。三吃：1原味、2加配料＋芥末（主持最愛）、3加高湯茶漬飯（不過不失）。"),
 ("V011","ドレスプリン","溝紋布甸（雞蛋味）","甜品",1200,"片中口述：布甸＋飲品套餐¥1,200；外部資料 cafe MARU SET ¥1,150–¥1,200","推薦","04:40","This is the 'Grooved Pudding' that I came here for","V011_pudding","自行將糖漿倒入頂部凹位，沿溝紋慢慢流下，過程療癒；蛋味濃、彈牙滑溜。"),
 ("V011","ミルクプリン","牛奶溝紋布甸（士多啤梨糖漿）","甜品","","片中未提價錢","推薦","05:41","This time I tried their Milk Grooved Pudding","V011_milkpudding","可選紅（士多啤梨）、藍、黃糖漿，主持選紅色；質感與雞蛋布甸一樣滑溜。夜間酒吧時段再訪時點。"),
 ("V012","シャンティールージュスペシャル","小倉紅豆忌廉多士（四款果醬）","主食",550,"片中口述：Geisha咖啡加¥550升級此多士套餐；外部資料早餐時段加¥350（macaroni／Noritake），價錢有出入，以店內為準","推薦","07:15","I ordered a cup of Geisha coffee and paid an extra 550 Yen to upgrade to this toast set","V012_toast2","紅豆泥＋忌廉＋四款口味果醬，簡單快捷又美味。點咖啡本身已送基本多士早餐。"),
 ("V013","味噌カツ","味噌豬排","主食","","片中未提價錢；外部參考約¥1,000–¥2,000/人","推薦（但有保留）","08:10","As for eating it with miso sauce at first, I thought it was quite interesting—salty and sweet","V013_misokatsu","味噌醬另上、可自行控制份量；頭幾件鹹香，食到一半開始覺膩，主持認為豬排配傳統微酸豬排醬更開胃。"),
 ("V014","上うな丼","上鰻魚丼（特上烤鰻魚丼）","主食",5800,"片中餐牌截圖：上うな丼 ¥5,800（税込）；tabiiro 亦載同一價錢","推薦","09:17","but instead ordered the 'Premium Grilled Eel Don'","V014_eeldon2","木盒上菜，九件厚切肥美鰻魚；主持要求少飯。炭香較鰻富士稍淡，但外脆內軟、去骨仔細、醬汁份量剛好。"),
 ("V014","きも吸い","鰻肝湯（升級）","湯",150,"片中口述：加¥150將湯升級為鰻肝湯","加錢升級（片中未評味道）","09:28","I also added 150 Yen to upgrade the soup to eel liver soup","V014_liversoup","由例湯加錢升級。"),
 ("V015","名古屋コーチン鶏皮","名古屋土雞雞皮串","串燒",420,"片中餐牌截圖：名古屋コーチン鶏皮 1本 ¥420（税込）","推薦","10:51","so I 'just' ordered a skewer of chicken skin","V015_skin","燒至乾身不油膩。餐牌截圖同時見雞腿肉¥480、雞胸¥430、雞肉丸¥380。"),
 ("V015","名古屋コーチンもも肉","名古屋土雞雞腿肉串","串燒",480,"片中餐牌截圖：名古屋コーチンもも肉 1本 ¥480（税込）","推薦","11:03","while the chicken thigh was very bouncy and juicy","V015_thigh","彈牙多汁。"),
 ("V015","名古屋コーチン唐揚げ","名古屋土雞炸雞","小食",600,"片中餐牌截圖：鶏の唐揚げ 3個 ¥600（税込）","一般／中規中矩","11:11","The fried chicken was a standard performance","V015_karaage","調味不多，吃得出雞肉新鮮多汁；主持稱表現正常。"),
 ("V015","手羽先唐揚げ","炸雞翼（手羽先）","主食／小食","","片中未提價錢","推薦（但難稱驚艷）","11:27","As for the highlight, the chicken wings, they are fried, not grilled","V015_wings","炸非烤，紅漆盒盛載；只以調味粉＋黑椒調味，不太鹹，炸後仍保留雞油肉汁。主持稱手撕食好味，但以此類食物性質而言難稱驚艷。唐揚げグランプリ最高金賞。"),
 ("V016","特上海鮮丼","特上海鮮丼","主食","","片中未提價錢；外部食評稱特上海鮮丼約¥2,000（2024年食記，僅供參考）","失望","12:32","I ordered the Premium Seafood Don and an order of Otoro (fatty tuna) sashimi","V016_seafooddon","吞拿魚碎、海膽、魷魚、三文魚、熟蝦、穴子、白身魚，種類豐富但味道淡；主持稱與福岡柳橋聯合市場食過的海鮮丼差好遠。"),
 ("V016","大トロ刺身","大拖羅刺身","小食","","片中未提價錢","失望","12:36","Speaking of the sashimi first, there were four large pieces","V016_otoro","四件大拖羅，外觀可以，但魚味淡、咬到筋。"),
 ("V017","みそかつ","味噌豬排","主食","","片中未提價錢；外部參考：長島Outlet店ロースとんかつ定食¥1,450（2025年資料，分店未確認，僅供參考）","一次就夠（食唔晒）","14:01","The problem is that their miso sauce is even saltier than Keitei's","V017_misokatsu","厚切豬排肉質嫩、帶肥，山椒芝麻調味好吃；但味噌醬預先淋滿全塊，食到一半醬汁完全滲入炸皮、變得極鹹，主持食了一半食唔晒，擔心腎臟。"),
 ("V018","大名味噌煮込みうどん","大名味噌煮込烏冬","主食","","片中未提價錢；外部參考：一般味噌煮込うどん¥1,430（じゃらん2025年資料），大名版本價錢未核實","烏冬口感好，但湯底過鹹","14:53","I ordered the 'Daimyo Miso Nikomi Udon' exclusive to this JR Nagoya Station branch","V018_udon2","JR名古屋駅店限定，配炸蝦＋名古屋土雞。湯底極濃稠、看似咖喱湯；烏冬僅煮至剛熟、硬身彈牙，主持喜歡；但味噌湯底太鹹。"),
 # --- video 3 (c5BG1kABIXU, Double Xu) ---
 ("V019","セルフチェックイン＋無料貸出（ヘアアイロン・加湿器）","自助Check-in＋免費借用（離子夾、加濕器）","設施","","片中未提價錢","方便／貼心","00:40","這家飯店都是透過機器自助式CHECK IN","D_new0","自助check-in機器介面有中文，職員會從旁協助；1樓有多樣嘢免費借用。"),
 ("V019","無料アメニティ＋入浴剤・保湿マスク","免費備品＋入浴劑／保濕面膜","設施","","片中未提價錢","推薦","01:00","我覺得他們家的備品是真的很齊全","D_new1","備品有防曬、卸妝、護髮乳、保濕乳液、髮膠、髮蠟、茶包等；仲有入浴劑同保濕面膜免費拎。"),
 ("V019","ツインルーム","雙人房","房型","","主持口述：住4晚，每晚約2,000出（未講明貨幣，疑為台幣）；外部參考：JTB雙人房1名（2名1室）約¥9,560–¥13,780/晚（2024年資料），以店內為準","細但乾淨企理","01:23","沒錯就是這麼的小巧可愛","D_new2","床唔算大，兩個人瞓勉強過得去、有啲迫；床尾有一人闊空間放戰利品；有吹風機、熱水壺、細冰箱、除濕機；廁所細但乾淨、無異味，有免治馬桶。"),
 ("V020","クリームコロッケカレー＋スクランブルエッグ","奶油可樂餅咖哩飯＋滑蛋","主食","","片中未提價錢","推薦","04:03","奶油可樂餅很好吃","D_new3","奶油可樂餅兩片，配滿滿滑蛋；可樂餅配馬鈴薯，沾少少咖喱醬都好食。主持話日本壹番屋咖哩比台灣更重口味、偏鹹口，飯配咖喱有燴飯感。"),
 ("V020","ロースカツカレー","豬排咖哩飯","主食","","片中未提價錢","推薦（驚豔）","04:44","但是這個豬排有讓我驚豔到","D_new4","麵衣認真酥脆，沾到咖喱都仲脆，皮帶甜味；豬排偏瘦。枱面有豬排醬同漬物，漬物單食微酸、放落咖喱可解膩，主持推薦配嚟食。"),
 ("V020","ココ・デ・モーニングDX（ホットサンドセット）","熱壓吐司早餐套餐（DX）","主食／早餐",858,"外部參考：ココ・デ・モーニングDX ¥858含稅（2026年8月食記）；舊價¥780（2023年資料），以店內為準；片中未提價錢","推薦","05:55","一咬下去我又先驚豔到","D_new5","DX套餐有熱壓吐司、乳酪、滑蛋、沙拉、德式香腸2條；主持揀火腿芝士熱壓吐司，入面有火腿、生菜、滿滿芝士醬，吐司外皮焦脆、醬超多。早餐8:00–10:30供應，唔可以用平板點，要同店員講。"),
 ("V021","カスタード イン ザ バウム（THE BAUM）","卡士達年輪蛋糕（THE BAUM）","商品／甜品","","片中未提價錢","推薦","08:42","超級好吃","D_new6","爵士之夢長島South Area 1F嘅THE BAUM出品（電話0594-45-1145，10:00–20:00）。手掌大嘅年輪蛋糕入面係卡士達，外層裹上焦糖，咬落去先被焦糖脆度嚇到，焦糖唔太甜；年輪蛋糕扎實唔鬆散；卡士達係主持未食過嘅口感，適合逛攰咗補充體力。"),
 ("V022","海鮮上天丼","海鮮上天丼","主食",1408,"外部參考：海鮮上天丼¥1,408（2024年4月食記）；片中未提價錢","推薦","09:21","他們的炸蝦吃起來是甜甜的","D_new7","配料：白身魚、海老2尾、烏賊、茄子、玉子、海苔、青龍（ししとう）。魷魚炸Q彈似鹹酥雞魷魚；炸蝦甜、蝦肉扎實；麵衣完全唔油；茄子有麵衣所以無茄味，連平時唔食茄子嘅主持都話好食；半熟玉子撈飯好食；飯濕潤適中，天婦羅醬唔過鹹；味噌湯另售。"),
 ("V022","江戸前天丼","江戶前天丼（超長穴子）","主食",1588,"外部參考：江戸前天丼¥1,588（大盛¥1,738，2024年4月食記）；片中未提價錢；主持口中嘅「鰻魚」實為穴子（星鰻）","推薦","09:53","入口即化","D_new8","配料：穴子、海老2尾、烏賊と小柱のかき揚げ、玉子、海苔、ししとう。穴子目測超過20公分，外皮酥中帶鬆、完全唔油，酥而不膩；魚肉扎實、有甘甜味，主持話食完想再點一條。"),
 ("V023","なばなの里イルミネーション 近鉄電車＆バス割引セットきっぷ","名花之里套票（近鐵電車＋巴士＋入場＋抵用券）","套票","","片中未提價錢；外部參考：近鉄名古屋出發特定日A大人¥3,670（2026–27年度，近鉄官網），2023年價錢未核實；片中口述桑名站出站要補¥240","推薦","06:27","套票會有坐到近鐵長島站的車票","D_new9","套票包括：近鐵車票、名花之里入場券、接駁巴士券、園區內抵用券。主持精算後認為用套票再補交通差額，可以剛好順玩Outlet＋名花之里一圈。留意：準急／特急／急行都搭得，但去大阪難波方向要留意；到桑名站用原車票出唔到閘，要出示車票補¥240；再轉2號月台往長島溫泉方向巴士（53號），車程約25分鐘坐到底站。"),
 ("V023","ウィンターイルミネーション（6エリア）","冬季燈海（六大區域）","亮點","","入場料見地點資料；片中未提個別區域價錢","推薦","11:53","名花之里的燈飾總共有六個區域","D_new10","入口一路都係滿滿燈飾。六區包括：楓葉燈飾（燈光打喺楓葉上，仙氣飄飄）、燈串小樹（不停變色）、足湯小屋（逛燈飾逛到一半可以泡腳，毛巾要另外買）、水上燈光秀、光之隧道、主題燈光秀。主持話「日本人好像燈都不用錢」，新北耶誕城完全無法比。"),
 ("V023","アイランド富士","富士山展望台（Island Fuji）","體驗",600,"片中售票機顯示每人¥600；外部核實：大人¥600、3歲至小學生¥300（食記），金券不可用、現金 only","排隊太多先放棄，未親身體驗","12:37","看到這個排隊的人龍我真的是先放棄","D_new11","富士山造型升降展望台，升到45米最高處，觀景台會360度旋轉，可以從唔同角度睇燈飾。主持因為排隊人龍太長而放棄，未親身體驗。","否"),
 ("V023","光のトンネル","光之隧道","亮點","","片中未提價錢","推薦","13:36","那種看不到盡頭的燈光隧道真的超級好拍超級美","D_new12","沿住柔和燈光迴廊前進，看不到盡頭嘅燈光隧道，超好拍。行完主隧道，返出口方向仲有一條花造型燈飾隧道，短啲但一樣靚，顏色變化展現花嘅唔同色彩。"),
 ("V023","テーマエリア「黄金のピラミッド」","主題燈光秀「黃金金字塔」","亮點","","片中未提價錢","推薦","13:54","以世界遺產三座大金字塔為主題","D_new13","2023年度冬季主題區，每年主題唔同；透過音樂、燈光變換投影效果，展現埃及神話嘅美麗同活力、尼羅河嘅繁榮。"),
 ("V023","コロッケ（松阪牛／はまぐり）","可樂餅（松坂牛／蛤蜊）","小食","","片中未提價錢；主持用園內抵用券購買","一般／普通","15:34","我覺得這可樂餅都還好","D_new14","名花之里餐飲區攤檔，兩款口味：松坂牛同蛤蜊。外皮酥脆唔油，內餡飽滿；松坂牛口味無咩特別，就係可樂餅；蛤蜊多啲海鮮味，但都係偏普通。"),
 ("V023","松阪牛たこ焼き","松坂牛章魚燒","小食","","片中未提價錢；主持用園內抵用券購買","不推薦","15:57","我沒有很推這個章魚燒","D_new15","一般章魚燒淋上松坂碎牛肉醬；醬汁偏甜、無咩牛肉味；章魚燒本體口感唔好，中間空心、章魚細細粒。"),
 ("V023","長島ビール園 小麦ビール","長島小麥啤酒","飲品","","片中未提價錢；主持用園內抵用券購買","推薦","16:01","小麥啤酒就超好喝","D_new16","長島Beer Garden出品小麥啤酒，無咩麥味、超順、清爽型。主持話後悔，應該將所有抵用券攞嚟買啤酒。"),
 ("V023","牛乳（原味）","牛奶（原味）","飲品","","片中未提價錢","一般／OK","16:20","喝起來就是正常就是牛奶沒有什麼特別的但還OK啦","D_new17","名產店見到瓶身可愛就買嚟試，有多種口味，主持買原味；飲落就係正常牛奶，無咩特別但OK。"),
 ("V024","トリプルルーム","三人房（三張單人床）","房型","","片中字幕：一晚港幣$900（3人，每人$300），日圓價未提","麻雀雖小，五臟俱全；乾淨，性價比高","00:38","就是麻雀雖小，五臟俱全","D4_new0","房內三張單人床"),
 ("V024","バスルーム","浴室","設施","","未提及","比想像中大，唔係平常沖完涼便到門口嗰種細size；非常乾淨","01:05","不是平常那種沖完涼便到門口的 size!","D4_new1",""),
 ("V025","セブンカフェ スムージー","水果沙冰（士多啤梨菠蘿香蕉＋乳酪）","商品","","片中未提價錢；外部參考：セブンカフェ思慕雪約¥298–420含稅（2026年官方資料）","最喜歡呢個配搭，更加creamy更加好喝；每日飲一至兩杯","01:39","士多啤梨菠蘿加香蕉的配搭，再加上乳酪，是更加 creamy 更加好喝","D4_new2","急凍水果四個口味"),
 ("V026","とんかつ弁当","炸豬排外賣便當","菜式",590,"片中口述¥590，約港幣$30","份量大、超脆、很好吃；港幣$30實在太抵","03:10","港幣$30實在太抵了！","D4_new3","久屋大通站地下街專賣炸豬扒店，店名片中未提"),
 ("V026","刺身盛り合わせ（テイクアウト）","刺身外賣盒","菜式",400,"片中字幕：一盒只是港幣$20（約¥400），日圓價未提","超級便宜，非常抵","03:20","一盒只是港幣$20，非常抵！","D4_new4","久屋大通站地下街漁市場；店名未確認（畫面標籤顯示「下一色」，口述疑似「夏之一式」）"),
 ("V027","コーヒーセット","咖啡早餐套餐","菜式",600,"片中口述¥600","600円的享受，很棒","04:50","有一杯咖啡，有一塊脆餅，有一些nuts","D4_new5","套餐包括咖啡、脆餅、nuts、厚多士配小倉紅豆"),
 ("V027","小倉トースト","小倉紅豆厚多士","菜式","","包含在¥600套餐內","超好吃！三食：牛油香→小倉紅豆→600円的享受；紅豆醬起沙、皮唔硬","05:10","非常好吃！我已經吃得剩下這麼少！超級好吃！","D4_new6","店內另有售新鮮麵包"),
 ("V028","名鉄バス パッケージ","名鐵巴士套票（名古屋站→名花之里→溫泉→回程）","門票",2500,"片中口述¥2,500/人","直達好方便；4月冇包名花之里門票嘅套票，要另外買飛","06:25","總共就是2,500Yen一個人","D4_new7","套票包括去程巴士、名花之里→溫泉巴士、回程巴士；近鐵要再轉巴士"),
 ("V028","入村料","入村門票","門票",2500,"片中口述：3人¥7,500，即每人¥2,500（門票¥1,500＋¥1,000園內消費券）；2026年燈飾期票價已升至¥2,500–3,200（官方）","—","07:10","裏面有1000円的入館消費券","D4_new8","入場時另派¥500消費券，可入秋海棠溫室"),
 ("V028","ネモフィラ","粉蝶花花海","亮點","","未提及","失望：花比想像中少，田主要只剩藍色花，超級不震撼；官網話就算冇櫻花都有鬱金香田園，但鬱金香喺旁邊","10:03","那塊田主要只剩下藍色花，就是超級不震撼的","D4_new9","拍攝時為4月，非燈飾期；主持期望見到鬱金香／櫻花"),
 ("V028","ベゴニアガーデン","秋海棠溫室","體驗",500,"片中口述：入場派¥500券入溫室","失望：溫室只是一片綠色，冇乜好看，影相又唔靚；肉眼睇可以，一次就夠","10:10","溫室只是一片綠色，也沒有什麼好看！","D4_new10",""),
 ("V029","露天風呂","露天風呂（17個戶外湯池）","體驗","","未提及（見入浴料一項）","非常推介；可以喺度玩半日","12:02","有不同的酸鹼度和溫度的溫泉！","D4_new11","溫泉內不能拍攝，片中用長島Resort官方頻道影片介紹"),
 ("V029","電気マッサージ風呂","室內電力按摩池","體驗","","未提及","微電流幫你舒筋活絡，仲有超強按摩柱","12:09","浸進去會有一些微電流去幫你通筋","D4_new12","官方影片畫面"),
 ("V029","大食堂","3樓大食堂","體驗","","未提及","好多嘢食，食咗碗很好味嘅烏冬","12:21","基本上很多東西吃，就吃了一個很好味的烏冬","D4_new13","官方影片畫面"),
 ("V029","入浴料","入浴料（15:00後優惠）","票價",1600,"片中口述：3點以後有折扣，¥1,600一個大人（2024年價）；官方現價15:00後¥1,900（2026-12-11核實）","非常推介，係名花之里同Outlet之間嘅充電站","11:19","3點以後就會有折扣，就是1600円一個大人","D4_new14",""),
 ("V030","アウトレットショッピング","Outlet購物","商品","","免費入場，購物價錢片中未提","挺好逛，接近300間店；主持掛住血拼冇拍太多片","12:39","有接近300間店舖","D4_new15","品牌包括Coach、Burberry、Nike、SHIPS、Urban Research、United Arrows；Outlet門口買巴士套票直達返名古屋站"),
 ("V031","本マグロ刺身（大トロ・中トロ・赤身）","本鮪刺身三種（大拖／中拖／赤身）","菜式","","片中未提價錢","大拖最好食，半入口即溶；赤身一點都唔腥、係甜嘅、大塊肉；三種油脂感一路遞增","14:03","油脂分布也高，就算赤身也不會有些腥","D4_new16","店舖以新鮮藍鰭吞拿魚聞名；日本人推介、評分3.x分"),
 ("V031","鶏レバー（生）","生雞肝","菜式","","片中未提價錢","很好吃：唔係熟雞肝嗰種粉狀，係滑嘅；麻油＋蔥，唔腥","15:10","熟的雞肝是粉狀的，這不是粉狀的，這是滑的！","D4_new17","片中口述稱「生雞肉」，畫面字幕寫明係雞肝；配麻油蔥、質感似蒟蒻／豆腐"),
 ("V031","名古屋コーチン 鶏刺し","名古屋交子雞刺身（半生）","菜式","","片中未提價錢","皮燒過、肉生；唔係人生食過最甜嘅雞，但同意係甜嘅、有滑甜味","16:10","他是半刺身的狀態，皮是燒過的，肉是生的！","D4_new18",""),
 ("V031","カニクリームコロッケ","蟹肉忌廉可樂餅","菜式","","片中未提價錢","唔係最厲害：忌廉比例太多、蟹肉比例太少、脆皮唔夠脆；但蟹肉＋蟹膏中和返係好吃嘅","17:16","但是它脆的皮，它不夠脆，它很薄皮，做不到那件脆的","D4_new19","菜名片中未講明，按畫面（金黃可樂餅配蟹肉＋蟹膏）判斷為蟹肉忌廉可樂餅，未完全確認"),
 ("V031","玉子焼き（自分で作る）","DIY玉子燒","菜式",420,"片中口述¥420，約港幣$20；包一斗蛋、一瓶油、玉子燒鍋set","質地非常滑，高湯非常濃、剛剛好；下次可以再嚟整","19:48","它的質地很滑，而且它的湯，它的高湯很濃，很好吃","D4_new20","自己動手整：蛋漿慢慢加、薄薄一層層燒；用日本靚蛋＋昆布／高湯"),
 # --- video 5 (lBW2-g8X1Tw, 醉旅宿 Merry Journey; 只提取兩間 Chikawa 店) ---
 ("V032","人魚島の草裙シリーズ","人魚島草裙系列","限定系列商品","","未提及","","12:18","像現在你看是這個，就是人魚島的草裙系列","D5_new0","片中展示嘅公仔掛飾系列，2026年7月拍攝時嘅款式；主持只展示，未見購買","否"),
 ("V032","楽園シリーズ／ベビーシリーズ","樂園系列／寶寶系列","限定系列商品","","未提及","","12:22","樂園系列，這是寶寶系列，也超級可愛的","D5_new1","主持話「兔兔小時候看起來就很皮」；2026年7月拍攝時嘅款式；主持只展示，未見購買","否"),
 ("V032","店舗限定スタンプ","各店限定印章","體驗","","未提及（片中無講收費）","主持話每次來都要蓋到好完美，係與寶寶們的記錄","12:44","因為每一間 Chiikawa Land 都有不一樣的印章可以蒐集","D5_new2","每間 Chiikawa Land 嘅印章都唔同，主持親身蓋印"),
 ("V033","店内焼き上げ","現場即製鯛魚燒","體驗","","未提及","","13:09","然後你這邊可以看到他現場做雕魚燒","D5_new3","字幕原文寫「雕魚燒」，係字幕錯字，實際係鯛魚燒；主持只睇製作過程，未見試食","否"),
 ("V033","うさぎ（チョコレート）","兔兔（朱古力味）","鯛魚燒",350,"含稅，片中價錢牌顯示","","13:30","像是兔兔是巧克力","D5_new4","片中只介紹口味，未見主持試食","否"),
 ("V033","ちいかわ（小倉あん）","吉伊卡哇（小倉紅豆味）","鯛魚燒",350,"含稅，片中價錢牌顯示","","13:35","然後吉伊卡哇是小倉紅豆","D5_new5","片中只介紹口味，未見主持試食","否"),
 ("V033","ハチワレ（クリーム）","小八（忌廉味）","鯛魚燒",350,"含稅，片中價錢牌顯示","","13:38","然後小八是奶油","D5_new6","片中只介紹口味，未見主持試食","否"),
 ("V033","くりまんじゅう（カレー）","栗子饅頭（咖喱味）","鯛魚燒",350,"含稅，片中價錢牌顯示","","13:40","栗子饅頭是咖喱口味","D5_new7","片中只介紹口味，未見主持試食","否"),
 ("V033","モモンガ（バニラ）","小桃（香草味）","鯛魚燒",350,"含稅，片中價錢牌顯示","","13:42","然後小桃是香草","D5_new8","片中只介紹口味，未見主持試食","否"),
 ("V033","ラッコ（レモン）","海獺師傅（檸檬味）","鯛魚燒",350,"含稅，片中價錢牌顯示","","13:46","海獺師父是檸檬","D5_new9","片中只介紹口味，未見主持試食；ラッコ口味屬週替わり性質，2026年7月拍攝時係檸檬味，之後會換","否"),
 ("V033","ちいかわ焼きグッズ","鯛魚燒系列周邊商品","周邊商品","","未提及","","13:12","也可以買到雕魚燒系列的周邊","D5_new10","字幕原文寫「雕魚燒」，係字幕錯字；片中可見手提袋、掛飾等周邊，未見主持購買","否"),
 # --- video 6 (Mi8o6COkGAU, 旅玩家 ZZ's Travel) ---
 ("V034","名古屋みやげ（NAGOYA GOLDENシリーズ等）","名古屋手信（NAGOYA GOLDEN系列等）","手信",2240,"片中價牌 ¥2,240／¥3,240（不同款式）","","01:15","Found this shop near Nagoya Station — perfect for tourists!","V6_new0","片中見金鯱造型手信盒及小食籃；主持只係行過，未見購買","否"),
 ("V035","客房（高層房・市景）","客房（高層房、市景）","客房","","未提及","房間景觀超棒","02:30","And the view from the room is just amazing!","V6_new1","雙床房，落地大窗望名古屋市景"),
 ("V035","朝食","早餐","餐飲","","未提及","","02:50","","V6_new1","片中見早餐碟，價錢未提及"),
 ("V036","うなぎひつまぶし","鰻魚三食飯","主食","","未提及","","03:50","① Eat it as is, savoring the original flavor","D6_new0","木桶盛鰻魚飯，鰻魚鋪滿飯面"),
 ("V036","ひつまぶし三通りの食べ方（わさび・ねぎ・海苔）","三食食法（芥末、蔥、紫菜）","食法","","已包入鰻魚飯","","04:00","② Add wasabi, green onion, and seaweed","D6_new1","鰻魚飯三食：①原味、②加芥末蔥紫菜、③茶漬（片中只見頭兩步）"),
 ("V036","名古屋コーチンプリン","名古屋交趾雞布甸","甜品","","未提及","甜品也超好吃","04:20","甜品也超好吃！","V6_new2","飯後甜品"),
 ("V037","アプリコット&チーズカンパーニュ","杏子芝士鄉村麵包","麵包","","未提及","我喜歡","05:50","This bread is Apricot & Cheese Campagne","D6_new14","片中主持即場食，話喜歡"),
 ("V037","ラテアートコーヒー","拉花咖啡","飲品","","未提及","","05:40","A cup of coffee to start the morning","V6_new3","SAWAMURA 杯拉花咖啡"),
 ("V037","抹茶ドリンク","抹茶飲品","飲品","","未提及","","05:40","","V6_new3","片中見枱面有抹茶飲品，與拉花咖啡同枱，未確認是否主持本人飲用","否"),
 ("V038","矢場とん みそかつ（フードコート店）","矢場豬排味噌豬排（美食廣場店）","主食","","未提及；外部參考：長島Outlet店ロースとんかつ定食 ¥1,450（2025年資料，V017）","","07:30","矢場味噌豬排 Misokatsu Yabaton","D6_new2","分店已確認：三井Outlet Park 爵士之夢長島美食廣場店——解決 V017 分店未確認問題（V017 只知係 Outlet 美食街分店，未知邊間）。V017（Maison CF 片）主持嫌味噌醬太鹹、食一半食唔晒；本片主持食咗，未見負評"),
 ("V038","ラーメン杉本","拉麵杉本","主食","","未提及（只展示）","","07:20","","V6_new4","片中見排隊及餐牌，只展示，未食","否"),
 ("V038","GODIVA","GODIVA","朱古力","","未提及（只展示）","","07:50","","V6_new4","片中只見店面，未入內","否"),
 ("V038","ナガシマスパーランド（外観）","長島Spa Land（外觀）","遊樂園","","未提及（未入場）","","08:00","","V6_new4","只從外面見到過山車，主持未入場","否"),
 ("V039","一番人気のうどんセット","最高人氣烏冬套餐","主食","","未提及；外部參考約 ¥1,000","","09:20","最後選擇了最高人氣的烏冬套餐","V6_new5","確實菜名未提及，只知係最高人氣嘅烏冬套餐"),
 ("V039","栄めし小路","榮美食街","美食街","","各店不同","","08:50","逛完Outlet之後，我回到酒店樓下的美食街","V6_new5","中日ビルB1F美食街，多間小店；Tamon 係其中一間"),
 ("V040","水の宇宙船","水之宇宙船（玻璃屋頂）","地標","","免費","","10:00","FUTURISTIC LANDMARK \"OASIS 21\"","V6_new6","從下面望玻璃屋頂；2026-11-04 起閉館維修至 2027-04-30"),
 ("V040","iCenter","iCenter（旅遊資訊中心）","設施","","免費","","12:00","","V6_new6","片中經過，未入內","否"),
 ("V040","ハリー・ポッター マホウドコロ 栄公園店","哈利波特魔法商店 榮公園店","專賣店","","未提及","","10:30","","V6_new6","片中餐廳／商店牌見 OPEN 10:00–21:00；主持只係經過","否"),
 ("V040","カフェ ヴィゴーレ コーヒー豆 100g","Caffe VIGORE 咖啡豆 100g","商品",1300,"片中價牌 100g ¥1,300","","11:20","","V6_new6","片中見 Caffe VIGORE 咖啡豆售價；主持未買","否"),
 ("V040","小倉トースト（店名未確認）","小倉吐司（店名未確認）","名古屋名物","","未提及；同店食物模型櫃見 parfait ¥1,200–1,300","","11:10","and found a place serving Nagoya's must-try red bean toast.","V6_new6","Oasis 21 B1F 內一間 cafe，店名未確認；主持只係發現，未食，之後去咗 Caffe VIGORE","否"),
 ("V040","顔パン（メケメケ）","笑臉麵包","麵包",200,"片中價牌 ¥200","","10:45","but today I felt like eating inside a restaurant,","D6_new12","Oasis 21 B1F 麵包店，店名未確認（價牌有「メケメケ」字樣）；主持未買，話今日想坐低喺餐廳食","否"),
 ("V041","フレンチトースト モーニングセット","法式西多士早餐套餐","早餐","","未提及；外部參考：morning set（多士＋沙律＋蛋）¥580（Tabelog食評）","","11:30","","V6_new7","片中見法式西多士早餐，價錢未提及"),
 ("V042","10Fロビー 眺望スポット","10樓大堂隱藏觀景位","觀景","","免費（館內）","","13:30","On the 10th floor…","V6_new8","大堂望出去見 Oasis 21 及 MIRAI TOWER；落雨日都睇到"),
 ("V042","館内大型インスタレーション","館內大型裝置藝術","展品","","已包入門票 ¥500（成人）","","13:30","","V6_new8","10F 大堂大型金屬網裝置（片中見魚形雕塑）"),
 ("V043","焼魚定食","燒魚定食","主食","","未提及；外部參考：鈴波定食 ¥1,650–1,760、銀だら定食約 ¥2,400–2,600（blog 估算）","主持最鍾意嘅燒魚","14:30","Having my favorite grilled fish.","D6_new13","片中未講明食邊款魚；門口餐牌有鈴波定食、銀だら定食、鈴波御膳"),
 ("V043","小鉢・副菜","小缽／配菜","配菜","","已包入定食","","14:40","","D6_new13","片中見豆腐等小缽"),
 ("V044","ポケモンセンターナゴヤ","Pokémon Center 名古屋","IP專賣店","","未提及","","15:30","","D6_new11","東館2F，10:00–21:00；入口展示有比卡超、時拉比、大菊花；中部唯一旗艦店，2024年由松坂屋搬來","否"),
 ("V044","パワーパフガールズ ポップアップ","飛天小女警快閃店","快閃店","","未提及","","16:00","","V6_new10","片中見快閃店","否"),
 ("V044","GOKUGOKU（無添加スムージー＆ジュース）","GOKUGOKU（無添加果昔及果汁）","飲品店","","未提及","","16:50","","V6_new10","無添加スムージー＆ジュース專門店；主持只係經過","否"),
 ("V044","GASHACOCO","GASHACOCO 扭蛋店","扭蛋",300,"¥300/次","","17:30","我扭了多少次才扭到？","V6_new10","Sanrio 扭蛋，¥300/次；主持扭咗多次"),
 ("V044","クレヨンしんちゃん ポップアップ","蠟筆小新快閃店","快閃店","","未提及","","16:30","","V6_new10","片中見快閃店","否"),
 ("V045","スポーツ用品（約30万点）","運動用品（約30萬件）","商品","","未提及","","17:50","Next stop — Japan's largest sports brand store.","V6_new11","主持行過店內，見 Nike 等品牌區；未見購買","否"),
 ("V046","幻の手羽先 5本","幻之雞翼 5隻","主食",660,"5本 ¥600（稅込 ¥660）","招牌最好食","18:30","幻の手羽先 5本 ¥600","V6_new12","辣度可揀；片中見點菜指示牌"),
 ("V046","手羽先（別味）","雞翼（另一口味）","主食","","未提及","不及招牌","19:10","but I still preferred the classic signature one.","D6_new4","口味未提及；主持試完話始終覺得招牌雞翼味道較好"),
 ("V046","みそ串カツ","味噌串炸豬肉","小食",363,"330円（稅込 363円）","","19:00","Deep-fried pork skewers in red miso sauce","D6_new3","片中餐牌見到，未確認主持點","否"),
 ("V046","鉄板ナポリタン","鐵板拿坡里意粉","主食",946,"860円（稅込 946円）","","19:00","Spaghetti with tomato ketchup sauce","D6_new3","片中餐牌見到，未確認主持點","否"),
 ("V046","海老天むす","蝦天婦羅飯糰","小食","","未提及","","19:00","","D6_new3","片中餐牌見到，未確認主持點；價錢未提及","否"),
 ("V047","ワッフル（クリーム添え）","窩夫配忌廉","甜品","","未提及","","19:50","Breakfast, sorted!","D6_new5","主持話「早餐有著落」；價錢未提及"),
 ("V048","参道屋台","參道屋台","小食攤","","未提及","","20:30","I'm sure the whole shrine will be packed with people later.","V6_new14","參道兩旁小食攤（薯仔、燒物等）；主持只係行過","否"),
 ("V048","本宮","本宮","參拜","","免費","","20:30","","V6_new14","片中見本宮一帶人多"),
 ("V049","庭園散策（池泉回遊式庭園）","庭園散策（池泉回遊式庭園）","散策","","已包入門票 ¥300（成人）","","22:00","","V6_new15","片中見林間小徑、瀑布、池塘"),
 ("V049","茶寮汐入","汐入亭茶寮","茶寮","","未提及；片中餐牌：抹茶アフォガード ¥750、クリームぜんざい ¥850、グリーンティフロート ¥650、お抹茶セット ¥1,200、ぜんざい ¥800","","22:30","The restaurant offers traditional Japanese dishes.","D6_new6","主持點了檸檬飲品，價錢未提及；餐牌另見抹茶冰淇淋配威化 ¥400、煎茶／焙茶 ¥600"),
 ("V049","錦鯉の池","錦鯉池","觀賞","","已包入門票","","23:00","","V6_new15","片中見錦鯉池"),
 ("V050","鳴門鯛焼本舗 大須仁王門通店（小倉あん鯛焼）","鳴門鯛魚燒本舖 大須仁王門通店（紅豆鯛魚燒）","小食",330,"紅豆／蕃薯各 ¥330（2026年社交平台資料）","主持話係日本最鍾意嘅鯛魚燒店之一","23:30","這是我在日本最喜歡的鯛魚燒店之一","V6_new16","地址：大須3-43-4，電話 052-262-0544；營業時間有出入：官方平日 10:30–22:00、土日 10:00–22:00，Retty 列每日 10:00–22:00。天然鯛魚燒（逐隻燒），十勝紅豆"),
 ("V050","タコとハイボール 大須東仁王門通店（チーズたこ焼き）","章魚配Highball 大須東仁王門通店（芝士章魚燒）","小食",1000,"8個 ¥1,000–1,100（Uber Eats 資料）","比較喜歡芝士味","24:30","但我比較喜歡芝士味","V6_new16","地址：大須3-36-29，電話 052-212-8709；營業時間：星期一／二／四 11:00–20:00、星期五／六 11:00–22:00、星期日 11:00–21:00、星期三休（官方 HP；一則 Tabelog 列星期三營業，有出入）"),
 ("V050","#C-pla","#C-pla 扭蛋店","扭蛋","","未提及","","26:00","我這個扭蛋迷","V6_new16","地址：大須3-26-26 Crest Osu 3A；主持自認扭蛋迷，只係行過","否"),
 ("V050","B-SIDE LABEL","B-SIDE LABEL 貼紙扭蛋","扭蛋",300,"¥300/次（貼紙扭蛋）","喜歡貼紙的必逛","26:20","喜歡貼紙的必逛！","V6_new16","貼紙扭蛋店","否"),
 ("V051","仁王門","仁王門","建築","","免費","","25:20","","V6_new17","片中見紅色仁王門"),
 ("V051","本堂・五重塔・鐘楼","本堂、五重塔、鐘樓","建築","","免費","","25:40","","V6_new17","片中見鐘樓、五重塔、香爐"),
 ("V052","味噌おでん 3種盛り","味噌關東煮 三種組合","主食",620,"片中餐牌：三種組合 620；官方餐牌：大根 ¥220、3種盛 ¥620、5種盛 ¥1,100、全種 ¥1,680、牛すじ ¥480","","26:40","I ordered Nagoya's famous miso oden.","D6_new7","名古屋獨有味噌味關東煮"),
 ("V052","前菜","前菜","配菜","","未提及","","26:30","","V6_new18","片中見前菜"),
 ("V053","多肉植物","多肉植物攤","攤檔",500,"片中見 ¥500","","27:40","","V6_new19","片中見多肉植物攤，¥500；主持只係行過","否"),
 ("V053","クレープ","可麗餅攤","攤檔","","未提及","","27:30","","V6_new19","片中見可麗餅攤","否"),
 ("V053","フレッシュジュース","鮮榨果汁","飲品","","未提及","","28:30","最後來一杯鮮榨果汁","V6_new19","果汁車；價錢未提及"),
 ("V054","天守（外観）","天守（外觀）","建築","","已包入門票","","29:40","","V6_new20","天守自2018年起閉館，只可外觀；木造重建目標2030年代初","否"),
 ("V054","本丸御殿","本丸御殿","建築","","已包入門票 ¥1,000（成人，2026-10-01起）","","31:00","","V6_new20","片中見本丸御殿鞋櫃"),
 ("V054","金シャチ横丁","金鯱橫丁","美食街","","各店不同","","31:40","","V6_new20","金シャチ橫丁美食街（宗春ゾーン／義直ゾーン），有手信店及金鯱造型商品；saien 喺宗春ゾーン，另立地點","否"),
 ("V054","石垣遺構","石垣遺跡","遺跡","","已包入門票","","31:00","但還有另一個值得參觀的景點","V6_new20","片中見石垣遺跡"),
 ("V055","ランチメインディッシュ（名称未確認）","午餐主菜（菜名未確認）","主食","","未提及；外部參考午餐約 ¥1,500（Gurunavi）","","31:50","Having lunch at this restaurant","D6_new10","黃色旋渦狀主菜配黑汁及薄荷；菜名片中未提及，唔估"),
 ("V056","麦わらストア 名古屋店","麥草帽商店 名古屋店","IP專賣店","","未提及","","32:20","","V6_new22","One Piece 專賣店，WANTED 通緝令裝飾","否"),
 ("V056","一番くじ","一番賞","抽獎","","未提及","","32:30","","V6_new22","片中見一番賞","否"),
 ("V056","星野書店 BOOKS HOSHINO","三星野書店","書店","","未提及","","32:30","","V6_new22","片中見雜誌連袋裝","否"),
 ("V056","キャラクター・キャンディーショップ（店名未確認）","角色／糖果店（店名未確認）","雜貨","","未提及","","32:10","","V6_new22","片中見角色／糖果店，店名未確認","否"),
 ("V057","味噌煮込うどん","味噌煮込烏冬","主食",1470,"片中落單機 ¥1,470","看起來有點煮過頭了？","33:10","看起來有點煮過頭了？","D6_new8","主持對烏冬外觀嘅即時反應；價錢係落單機實價"),
 ("V057","味噌煮込うどん 肉と九条葱","味噌煮込烏冬（肉及九條蔥）","主食",1970,"片中落單機 ¥1,970","","33:10","","D6_new8","片中落單機價錢，未確認主持點","否"),
 ("V057","名古屋コーチン、エビ天ぷら","名古屋交趾雞、蝦天婦羅","主食",2460,"片中落單機 ¥2,460","","33:10","","D6_new8","片中落單機價錢，未確認主持點；另見雞肉 ¥2,020、米飯 ¥280、加大份 ¥400","否"),
 ("V058","赤あん大判焼","紅豆大判燒","小食",550,"5個 ¥550；價牌：6個 ¥660、7個 ¥770、9個 ¥990、10個 ¥1,100、15個 ¥1,650、16個 ¥1,760、17個 ¥1,870、19個 ¥2,090、20個 ¥2,200（每隻約¥110）","","34:10","最後我選了紅豆口味","D6_new9","主持排長龍買紅豆口味；價錢係片中價牌實價"),
 ("V058","白あん大判焼","白豆沙大判燒","小食",550,"5個 ¥550（與紅豆同價，每隻約¥110）","","34:00","","D6_new9","片中價牌見白あん，未見主持買","否"),
 ("V059","客房","客房","客房","","未提及（房價未提及）","","34:30","","V6_new25","片中結尾見客房畫面"),
 ("V059","コストパフォーマンス","性價比","評價","","未提及","CP值非常高","34:30","and this one has an amazing value for money.","V6_new25","主持話呢間酒店 CP 值非常高"),
 # --- video 7 (GDO78xs1nTE, 風信子與旦那) ---
 ('V060','見守り猫とこにゃん','巨型招財貓とこにゃん','亮點','','免費','主持專程去睇，話背面原來係平的，好奇心得以滿足','00:01:39','其實它的背後是平，後面不是立體','D7_new0','日本最大級招財貓之一，高3.8m、闊6.3m；名鐵常滑站月台／車窗都望到。'),
 ('V060','土管坂','土管坂（陶器牆斜坡）','亮點','','免費','正面','00:01:49','在街上還有很多陶器砌成的牆壁','D7_new1','1870年代土管及古燒酎瓶砌成嘅牆，散步道名景。'),
 ('V060','登窯（明治時期）','明治時期登窯','亮點','','免費（外觀）','正面','00:01:53','也有建於明治時期的燈窯','D7_new2','東榮窯，1887–1974年使用，日本最大登窯之一（Trip to Japan）。'),
 ('V061','手作りパン','手作麵包','麵包','','未提及','主持只係介紹，未見試食','00:02:06','在風舍可以買麵包','D7_new1','招牌包括蜜瓜包、菠菜芝士煙肉佛卡夏（網上資料）。',"否"),
 ('V061','常滑牛乳（原味）','常滑牛奶（原味）','飲品','','未提及','不錯，真的很滑','00:02:18','不錯，真的很滑','D7_new3','對面攤位買到，300ml樽裝；主持話「常滑牛奶 時常都滑」。'),
 ('V061','常滑牛乳（コーヒー牛乳）','常滑牛奶（咖啡牛奶）','飲品','','未提及','主持提及有咖啡牛奶同原味，只試咗原味','00:02:13','有咖啡牛奶和原味牛奶','D7_new4','同攤位另一款口味。',"否"),
 ('V062','Deluxe Chapel View Twin','豪華教堂景雙床房','房型','','約¥12,000–19,000/晚（片中畫面文字；主持口述約¥10,000–20,000）','房間望到教堂尖端，正面望住佢','00:03:31','這是我今晚的房間也是Deluxe Twin','D7_new5','部分房型可望列車景（Deluxe Twin Train View，JR資料）。'),
 ('V062','チャペル夜景','教堂夜景','設施／景觀','','免費（住客）','今晚的夜景，教堂景，真的沒試過這個景觀','00:05:17','各位觀眾，今晚的夜景','D7_new6','由房間窗望出去嘅教堂夜景。'),
 ('V062','図書館トイレ','圖書館廁所','設施','','免費（住客）','主持話廁所好特別，牆身係書架圖案','00:03:49','我發現廁所很特別','D7_new7','廁所牆身貼滿書架圖案壁紙。'),
 ('V062','バースデープラン（5大特典）','生日計劃（5項特典）','計劃','','追加費用先可以點大蛋糕（平時一半尺寸）；特典價錢未提及','主持介紹，未親身訂','00:04:18','如果你訂回他們的生日計劃的話，其實會包五項特典','D7_new8','特典包括：青波線列車造型蛋糕、電車造型匙羹叉、小冊子（LEGOLAND官方合作夥伴購物／餐飲贈品）、貼紙、LEGOLAND小童免費門票一張；唔使正日，遲／早都得。',"否"),
 ('V062','朝食ブッフェ（シェフズライブキッチン）',"早餐自助餐（Chef's Live Kitchen）",'餐飲','','單買約¥4,000/人（NEWT）；主持房價包早餐與否未提及','款式多，亦有當地名物供應，很精緻','00:06:05','你沒看錯！早餐可以看着教堂吃，款式多，亦有當地名物供應','D7_new9','2F，7:00–10:00（L.O. 9:30）；3歲以上小童¥1,600、小學生¥2,300（2024-04-01起）。'),
 ('V063','ラグジュアリーブランド（LV、カルティエ等）','國際名店（LV、Cartier等）','商品','','未提及','未開張，主持只係外觀介紹','00:06:46','有名店，例如有 Louis Vuitton，有Cartier','D7_new10','1F主畫廊有Hermès、Chanel、LV、Cartier大型複式店（11:00–19:00，Hermès星期二休）。',"否"),
 ('V063','レストラン＆TOHOシネマズ','餐廳及TOHO戲院','餐飲／娛樂','','未提及','未開張，主持只係外觀介紹','00:06:55','也有大量的餐廳和戲院','D7_new11','TOHOシネマズ名古屋榮 5–9F，10銀幕1,655席；B2F餐廳／咖啡18間、B1F甜品／咖啡16間、4F高級餐廳7間（包括炭燒鰻富士榮店）。',"否"),
 ('V064','シャンティルージュスペシャル','Chantilly Rouge Special 招牌多士','多士・早餐','','升級 +¥550（片中畫面文字）','自製果醬加紅豆蓉，以為好甜，點知啱啱好','00:07:40','招牌多士上會加上自製果醬和紅豆蓉，以為是很甜，誰知道剛剛好','D7_new12','多士上加自製果醬＋紅豆蓉＋忌廉＋水果醬；點一杯飲品升級多士套餐。'),
 ('V064','ゲイシャコーヒー','Geisha咖啡','咖啡',900,'','加一杯好咖啡，立刻充滿電','00:07:45','加一杯好咖啡，立刻充滿電','D7_new13','餐牌：Blend咖啡¥650、Special¥650、Geisha¥900、Cafe au lait¥900。'),
 ('V065','上ひつまぶし','上鰻魚飯','鰻魚飯',5250,'','蒲燒味濃、有焦香味、甚至有啲焦糖味；魚肥美、油光','00:10:06','蒲燒的味道會比較濃，有點焦香味','D7_new14','約1條鰻魚、飯多；主持話「五千多日元」約二百幾蚊港幣。'),
 ('V065','塩だれひつまぶし','鹽醬鰻魚飯','鰻魚飯',5800,'','顏色偏白、超脆，唔會因為醬汁太濃蓋過魚味','00:09:48','哇，超脆，聽到嗎？不會因為醬汁太濃味，蓋過了魚味','D7_new15','朋友叫，主持試食；8款藥味；原為JR名古屋駅店限定（2017）、2023年天白本店限定復刻，現名駅3丁目店有售。'),
 ('V065','ひつまぶし三種食法','鰻魚飯三種食法','食法','','包喺鰻魚飯入面','茶漬飯可以洗走蒲燒醬汁，令魚味更突出','00:10:15','茶漬飯，可以洗走蒲燒鰻魚上的醬汁，即是會沖一沖掉醬汁，令到魚的味道更突出','D7_new16','第一種：原味；第二種：加藥味（蔥、芥末、漬物等）；第三種：加出汁做茶漬飯。'),
 ('V066','A5飛騨牛寿司（2貫）','A5飛驒牛壽司（2件）','小食',700,'','每一次吃都覺得很開心；其他觀光區同款要¥900–1,000，呢度¥700平','00:18:52','這是便宜的700日元，有兩款是A5等級的飛驒牛壽司','D7_new17','店名未確認（城下町路邊攤／店鋪）。'),
 ('V066','ハート抹茶スイーツ','心形抹茶甜品','甜品','','甜品＋飲品套餐 ¥1,000+（片中口述）；單品價錢未提及','好可愛，上面鋪咗抹茶粉','00:19:15','看這個很可愛的心形甜品，上面鋪了抹茶粉','D7_new18','店名未確認（城下町茶店）；心形呼應三光稻荷神社嘅心形繪馬。'),
 ('V066','シャーベットフルーツドリンク','雪葩水果特飲','飲品',800,'','正面','00:19:35','這杯是800日元','D7_new19','上面有雪葩＋大量水果；店名未確認。'),
 ('V066','桃ドリンク','蜜桃飲品','飲品',700,'','正面','00:19:40','700日元','D7_new20','杯入面有蜜桃；店名未確認。'),
 ('V067','ハート絵馬','心形繪馬','參拜','','價錢未提及','主持話「呢個繪馬真係好靚」，但未見佢寫／掛','00:21:00','這個繪馬真的很漂亮','D7_new21','粉紅色心形繪馬，掛滿成幅牆。',"否"),
 ('V067','桜お守り・縁結守','櫻花護身符／緣結守','護身符','','價錢未提及','主持話好靚，但話「不可以拍給大家看」，未見購買','00:21:05','其實它那些護身符都很漂亮，我看到一個是櫻花，粉紅色的櫻花形狀','D7_new22','櫻花形護身符＋吊石圈住一條嘅款式。',"否"),
 ('V067','ハート願掛け石','心形許願石','參拜','','價錢未提及','未見主持寫願望','00:21:22','另外還可以買一個心形的石頭，可以寫你的願望，放在稻荷的狐狸前','D7_new23','寫願望後放喺稻荷狐狸像前。',"否"),
 ('V068','天守登閣','天守登閣','參觀',1000,'','主持話當年第一次嚟已經被震撼，到而家都依然覺得非常漂亮','00:21:51','我當年第一次去的時候，是被它震撼到','D7_new24','國寶天守，木造；另有城＋有樂苑套票¥2,000（2026-03-01改定後）。'),
 ('V068','木造急階段','木造急樓梯','參觀','','包喺門票入面','愈舊嘅城愈要行樓梯，每級比較高，要有腳骨力先挑戰到','00:22:21','每級樓梯也比較高，所以有腳骨力的朋友，就可以挑戰一下','D7_new25','木造樓梯為主，級級較高。'),
 ('V068','天守からの眺望（木曽川）','天守景觀（木曾川）','景觀','','包喺門票入面','正面','00:21:56','到現在我去過那麼多日本的城池城堡之後，依然都覺得它非常漂亮','D7_new26','天守頂層可望木曾川及犬山市景。'),
 # --- video 8 (gC8cN8Weqzk, Yuitabi) ---
 ('V069', '商店街散歩（アリス・ミステリー本専門店・古着屋）', '商店街散步亮點（Alice on Wednesday入口、推理小說專門店、古著店）', '亮點', '', '免費行街', '覺得好多有趣小店，行吓都開心；只係行過，冇入去', '01:44', 'これはアリスの世界？', 'D8_new0', 'Alice 店門牌寫「Alice on Wednesday」；推理書店招牌寫「ミステリー本専門店」，正式店名未確認；三間都冇入去。', '否'),
 ('V069', '食べ歩きスポット', '邊行邊食名所', '亮點', '', '免費；小食另計', '主持話係食べ歩き人氣地點', '01:33', '食べ歩きで人気スポットの大須商店街に来ました', 'V8_new0', '今次喺商店街食咗コンパル同新雀，兩間另立卡。', '否'),
 ('V070', 'エビフライサンド', '炸蝦三明治', '主食', 1200, '片中食物模型價牌 ¥1,200', '蝦仁飽滿鮮嫩，高麗菜多到溢出，炸豬排醬＋塔塔醬雙重搭配絕配；主持話如果喺家鄉會每週去', '04:27', 'エビがぷりっぷりで最高です', 'D8_new2', '三明治入面仲有玉子燒同大量高麗菜絲；價錢由片中模型價牌親眼確認。'),
 ('V070', 'アイスコーヒー', '冰咖啡', '飲品', 500, '外部參考：juno.nagoya（2026）¥500；片中無提價錢', '味道濃鬱，同普通冰咖啡有啲唔同', '04:01', 'コクがあって、おいしい！いつものアイスコーヒーとひと味違う', 'D8_new3', 'コンパル式飲法：熱咖啡加忌廉，由客人自己倒入裝滿冰嘅杯急速冷卻。'),
 ('V071', 'みたらし団子', '御手洗團子', '甜品', 100, '片中字幕及畫面文字 ¥100', '醬油香味令人無法抗拒，團子軟糯，唔甜，好食', '05:54', 'お団子はとにかく柔らかいです！', 'D8_new4', '落單後即刻喺店前炭火烤；畫面有「みたらし団子 ¥100」文字。'),
 ('V071', 'きなこ団子', '黃豆粉團子', '甜品', 100, '外部參考：まっぷる／るるぶ ¥100；片中無提價錢', '主持話下次想試', '06:00', '次はきなこ団子も食べたいです', 'V8_new2', '今次冇食；截圖用店面圖，簷篷寫住「きなこ団子」。', '否'),
 ('V072', '神鶏様', '神雞', '亮點', '', '免費參拜', '親眼見到好開心', '07:10', '「神鶏様」と出会えたら幸運が訪れると言われているそうです', 'D8_new5', '住喺神宮入面嘅黑公雞，被視為神嘅使者；回程時已經唔見咗。'),
 ('V072', '大楠', '千年大樟樹', '亮點', '', '免費', '感覺可以從中汲取力量', '08:00', '大楠は樹齢1,000年を超える御神木です', 'D8_new6', '樹齡超過1,000年嘅御神木。'),
 ('V072', '信長塀', '信長牆', '亮點', '', '免費', '對歷史背景有興趣，專程去睇', '08:28', '1560年桶狭間の戦いの前に織田信長が熱田神宮で必勝祈願をしたそうです', 'D8_new7', '織田信長喺桶狹間之戰前祈願，戰勝後捐建嘅牆。'),
 ('V072', '本宮参拝', '本宮參拜（草薙神劍）', '亮點', '', '免費參拜', '感覺心靈得到淨化', '09:18', '心が浄化されたような気がしました', 'V8_new3', '先喺手水舎淨身再參拜；神宮供奉三種神器之一草薙神劍。截圖用本宮圖。'),
 ('V072', '御朱印', '御朱印', '體驗', '', '片中未提及；初穂料お気持ち（300円以上が目安，外部參考 2026-12）', '收藏又添一張珍貴御朱印', '09:29', '大切な御朱印がまたひとつ増えました', 'D8_new8', '神宮內外多處可領御朱印；費用係隨喜捐獻，主持冇講俾咗幾多。'),
 ('V073', 'ひつまぶし', '鰻魚三食飯', '主食', 4950, '外部參考：まっぷる（2026）¥4,950，包藥味、出汁、吸物、漬物；片中無提價錢', '皮香脆、魚肥美；茶泡飯食法最鍾意；下次嚟名古屋一定要再食', '10:56', '皮が香ばしくて、とてもおいしいです！', 'D8_new9', '分成四份：第一份原味、第二份加藥味、第三份茶泡飯、第四份揀最鍾意嘅食法。'),
 ('V074', '水の宇宙船（夜景）', '水之宇宙船夜景', '亮點', '', '免費', '太美，好似太空船', '12:12', 'わぁ！なんてキレイなんだろう', 'V8_new5', '2026-11-04 至 2027-04-30 閉館維修；截圖用夜景主圖。'),
 ('V074', 'ガラス屋根の水流', '玻璃屋頂流水', '亮點', '', '免費', '水流好似薄紗，幻想又美', '12:41', 'ガラスの上には薄いベールのように水が流れていて幻想的です', 'D8_new10', '燈光顏色會變化；被形容為日本代表性打卡點。'),
 ('V075', 'シングルルーム', '單人房', '房型', '', '片中未提及；外部參考約¥7,900起／晚（travelist，2026-12）', '房間乾淨，床幾大', '14:21', 'お部屋は綺麗です', 'D8_new11', '約12–13㎡、140cm床（訂房來源）；有分體睡衣、整體浴室、空雪櫃。'),
 ('V075', '1階コンビニ', '一樓便利店', '設施', '', '未提及', '主持話好方便', '13:56', 'ホテルの1階にコンビニがあって便利です', 'V8_new6', '主持只係提及，片中冇影到便利店本身；JTB介紹亦有提及。截圖用酒店外觀圖。', '否'),
 ('V076', 'villageぴよりん', 'village限定小雞布甸', '甜品', 750, '外部參考：2026年開業報道／食評 ¥750；片中無提價錢', '濃厚布甸，超好食', '17:37', '濃厚なプリンでとってもおいしいです...!', 'D8_new12', '咖啡店限定；同普通版唔同，冇巴伐利亞忌廉，淨係布甸，配焦糖醬。'),
 ('V076', 'ぴよりんクリームソーダ', '小雞忌廉梳打', '飲品', 980, '外部參考：2026年菜單報道 ¥980；片中無提價錢', '復古風味，好飲，雪糕濃厚', '17:53', 'このクリームソーダも昔ながらの味でおいしいです', 'D8_new13', '報道指有士多啤梨／蜜瓜兩款；畫面係綠色似蜜瓜，但主持冇講明口味，唔當已確認。另附糖漿可自己加。'),
 ('V076', 'オリジナルグッズ', '原創周邊商品', '商品', '', '未提及', '買到想要嘅周邊，好滿意', '18:42', 'お目当てのグッズも購入できて満足です', 'D8_new14', '物販區據報道有100款以上商品，以village限定設計為主。'),
 ('V077', '天守閣・石垣', '天守閣外觀及石垣', '亮點', '', '門票另計（成人¥1,000，2026-10-01起）', '白牆好美，近看好有迫力', '19:57', 'すごい！近くで見ると迫力があります', 'V8_new8', '天守閣內部自2018年5月起因耐震不足關閉。截圖用城門圖。'),
 ('V077', '本丸御殿', '本丸御殿', '亮點', '', '門票包', '到處精緻美麗，令人流連', '20:46', '1945年の空襲で焼失しましたが2018年に当時の姿が復元されました', 'D8_new15', '有金色屏風畫；1945年空襲燒毀，2018年按原貌復原。'),
 ('V077', '御城印', '御城印', '商品', 300, '片中畫面 ¥300', '喺手信店買咗', '21:07', 'お土産屋ではもちろん御城印も購入しました', 'D8_new16', '價錢由畫面文字「御城印 ¥300」親眼確認。'),
 ('V077', '金シャチ横丁', '金鯱橫丁', '亮點', '', '免費入場；餐飲另計', '可以品嚐名古屋美食嘅餐飲娛樂場所', '21:51', '金シャチ横丁は名古屋めしを楽しめる', 'D8_new17', '今次食嘅矢場とん喺義直區；第六條片嘅 saien 喺宗春區，唔好撈亂。'),
 ('V078', 'ロースとんかつ御膳', '味噌豬里肌排定食', '主食', 1660, '外部參考：ふるなびトラベル（2026-11）¥1,660；片中無提價錢', '肉質鮮嫩多汁，味噌醬多到停唔到；食完由HP5回到約HP40', '22:50', 'お肉が柔らかいです', 'D8_new18', '店員會即場將味噌醬淋上豬排；主持當時熱到唔舒服，仲飲咗可樂補糖。'),
 ('V079', '赤レンガ建物群', '紅磚建築群', '亮點', '', '入園免費', '紅磚建築好有印象', '24:00', '美しい赤レンガの建物が印象的です', 'D8_new19', 'Noritake 創業地嘅舊廠房建築。'),
 ('V079', '緑の庭園散歩', '綠意庭園散步', '亮點', '', '入園免費', '綠樹成蔭，好療癒', '24:11', '緑がいっぱいでとても癒されます', 'D8_new20', '有小溪、噴泉、草地；主持冇入收費工藝中心／博物館。'),
 ('V080', '巨大な本棚フォトスポット', '巨大書架打卡點', '亮點', '', '免費', '好似置身童話世界，好興奮', '24:49', 'ここには巨大な本棚が話題のフォトスポットがあります', 'D8_new21', 'TSUTAYA BOOKSTORE 1–2樓；書架約4米高，天花鏡反射造成巨大效果。'),
 ('V080', 'スターバックス', '星巴克休息', '咖啡', '', '未提及', '休息一下，景色療癒，HP逐步恢復', '25:15', 'スタバで一休み', 'D8_new22', 'TSUTAYA BOOKSTORE 入面嘅星巴克；來源指可以拎最多3本書入去睇。飲品名同價錢主持冇提。'),
 ('V081', 'ひつまぶし', '鰻魚飯三吃', '鰻魚飯', '', '未提及（外部參考：¥4,950含稅，JR東海ツアーズ 2025年12月資料）', '主持話「叔叔覺得可以哦」，又話食嘢唔使太拘束、「感覺對了，一切就都對了」；三種食法：第一碗原味、第二碗加蔥花芥末、第三碗淋高湯做泡飯', '00:43', '它最有名的是鰻魚飯三吃／第一碗什麼都不加，是原味／第二碗可以加一點葱花芥末之類的／第三碗淋上高湯變成泡飯的感覺', 'D9_new0', ''),
 ('V081', 'うなぎ長焼き（菜名未確認）', '蒲燒鰻魚（紅盒裝，菜名未確認）', '鰻魚料理', '', '未提及', '主持冇特別評價呢道菜', '01:15', '（畫面：紅色盒裝蒲燒鰻魚配漬物，主持旁白講緊鰻魚飯三吃嘅由來）', 'D9_new1', '菜名未確認：畫面見紅盒裝切件蒲燒鰻魚，似長焼定食或鰻重嘅鰻魚部分，主持冇講菜名，唔估。外部餐牌參考：長焼定食¥4,100、上長焼定食¥5,700（fuku-ya.jp 整理，2026-12-11查），但唔知係咪呢道。'),
 ('V082', 'イルミネーション期間 入村料', '燈飾期間入村門票', '門票', 2500, '片中官方票價頁畫面：10/18–11/21 ¥2,500、11/22–12/22 ¥3,000、聖誕12/23–25 ¥5,000（預售）／¥5,500；含¥1,000園內金券（聖誕¥2,000）及ベゴニアガーデン入館；小學生未滿免費', '主持話票價隨季節同活動唔同，成人大概¥2,500–3,000，特別日子貴啲；門票附園內購物券，可喺餐廳抵用', '02:13', '票價會隨著季節跟活動不一樣／大人大概在2500到3000日元左右／門票會附可以在園區裏面用的購物券', 'D9_new2', '近鐵電車＋巴士有優惠套票，主持建議冇開車嘅人研究下。'),
 ('V082', '里の湯', '里之湯（天然溫泉）', '溫泉', '', '未提及（外部參考：小學生以上¥1,200，るるぶ&more 2026-12-11查；另有來源寫¥1,300，JeePe 2026-12-11查，兩者有出入；入村料另計）', '主持冇親身去浸，只係介紹：另外付錢嘅天然溫泉，有露天風呂，玩一整日可以考慮', '02:29', '這裏還有要另外付錢的天然溫泉里之湯／裏面有露天風呂／如果你打算玩一整天的話，可以考慮一下', 'D9_new3', '截圖係片中展示嘅官方網頁畫面，唔係主持親身拍攝。營業11:00–21:00（外部資料）。', '否'),
 ('V082', '光の花畑（ミレニアムガーデン）', '光之花畑（入園區）', '燈飾亮點', '', '包喺入村料內', '主持話呢度算係開胃菜，冇到好震撼，影相普普通通，要抓對角度先得', '02:55', '算是剛進園區的開胃菜吧／沒有到很震撼／拍照起來也普普通通／要抓對角度才行哦', 'D9_new4', ''),
 ('V082', 'ツインツリー', '教堂前雙子大樹', '燈飾亮點', '', '包喺入村料內', '主持介紹：教堂前面兩棵好有代表性嘅大樹，樹身同每根樹枝都掛滿LED燈，聽講曾經入選日本最美樹木之一', '03:21', '教堂前面這兩棵很有代表性的大樹／樹的外面跟每一根樹枝都掛滿了LED燈／聽說他們曾經被選進日本最美樹木之一哦', 'D9_new5', ''),
 ('V082', '水上イルミネーション「光の大河」', '水上燈光秀「光之大河」', '燈飾亮點', '', '包喺入村料內', '主持話據說係日本最大規模水上燈光秀之一，模擬河川、水流同瀑布，但效果比較一般：燈用得比較少，背景太黑，相機影出嚟雜訊好多', '03:43', '據說這是日本最大規模的水上燈光秀之一／但是效果比較一般／燈用的比較少／加上背景太黑', 'D9_new6', ''),
 ('V082', '紅葉ライトアップ', '紅葉燈飾（花與燈）', '燈飾亮點', '', '包喺入村料內', '主持介紹季節睇點：11月底至12月底睇紅葉、2月底至3月底垂枝梅同河津櫻、3月底至4月底鬱金香；今次睇到紅葉', '04:19', '就是有花又有燈／11月底到12月底可以看紅葉／叔叔這次來看到的是紅葉哦', 'D9_new7', '轉錄稿「錘枝梅」「合金鷹」「玉金箱」係語音辨識錯字，按燒錄字幕同季節常識應為垂枝梅、河津櫻、鬱金香。'),
 ('V082', '華回廊（200m光のトンネル）', '華回廊（200米光之隧道）', '燈飾亮點', '', '包喺入村料內', '主持大推：全長約200米招牌景觀，日本數一數二，入選「死前一定要去的世界絕景」；暖色調、花瓣形LED，園內最多人停低影相；嗰種美相機拍唔出，一定要親自嚟', '05:03', '全長大概200公尺的招牌景觀／在日本可以數一數二的美景／那種美相機真的拍不出來了／這個一定要親自來', 'D9_new8', ''),
 ('V082', '100mの光のトンネル「波」', '100米光之隧道「波」', '燈飾亮點', '', '包喺入村料內', '主持話「波」即係海浪意思，100米長，用燈光做出海浪打過嚟嘅感覺，冷色調、葉形燈，美到不行', '05:40', '這裏的波就是Nami海浪的意思／是一條100公尺長的光之隧道／它用燈光調節做出海浪打過來的感覺／也是美到不行', 'D9_new9', '名稱按片中標題卡「100mの光のトンネル『波』」。'),
 ('V082', 'メインテーマエリア「ジパング」', '主題區「ZIPANGU 黃金之國」', '燈飾亮點', '', '包喺入村料內', '主持話每年換主題，今次主題（轉錄稿作「明風復世」，應為ジパング）有一段段燈光表演，睇完覺得超值得', '06:10', '每年都會換主題的區域／會有一段段的燈光表演／看完真的覺得超值得的', 'D9_new10', '主題名片中旁白轉錄唔清，網上核實2025–26季主題為「ジパング」（官方press release／多個來源，2026-12-11查），畫面中央係約35米高富士山造型燈飾。'),
 ('V082', 'ベゴニアガーデン', '秋海棠花園（大溫室）', '溫室花園', '', '燈飾期間門票包入館；主持話如果要另外付錢就唔睇都冇關係', '主持話一年到頭開滿花嘅大溫室；門票寫明包入館就用門票入，冇就要另外買；今次好似只有全包票；如果要另外付錢，覺得唔睇都冇關係，但嚟都嚟咗自己睇住辦', '06:54', '這是一個一年到頭都開滿花的大溫室／如果要另外付錢的話／叔叔是覺得不看也沒關係了／但是來都來了', 'D9_new11', ''),
 ('V083', '名古屋三越 栄店', '名古屋三越榮店百貨本館', '百貨公司', '', '未提及', '主持將三越列為榮商圈聚集嘅大型商場之一，冇入內逛', '00:58', '這裡聚集了多間大型商場（畫面標示：三越、松坂屋、PARCO）', 'D10_new0', '截圖為三越地下入口；片中提及松坂屋嗰陣畫面其實都係呢個三越入口，冇影到松坂屋本身。', '否'),
 ('V084', 'ポケモンセンターナゴヤ', 'Pokemon Center Nagoya（寶可夢中心名古屋）', 'IP專賣店', '', '未提及', '主持話鍾意卡通就唔可以錯過，列為必去店舖之一', '01:06', '絕對不能錯過PARCO／裡面有Chiikawa Store、Pokemon Center（主持旁白歸類，實際位置見備註）', 'D10_new1', '位置更正：Pokemon Center Nagoya實際喺松坂屋名古屋店本館5F（2013年由綠洲21遷入，營業時間10:00–19:30，外部核實2026-12-11），唔喺PARCO入面；主持旁白將佢同PARCO店舖一齊列舉。截圖大樹裝置係松坂屋5F店內。'),
 ('V084', '松坂屋名古屋店 本館・南館・北館', '松坂屋名古屋店三館', '百貨公司', '', '未提及', '主持將松坂屋列為榮商圈大型商場之一，冇入內逛百貨部分', '00:59', '這裡聚集了多間大型商場（畫面標示：三越、松坂屋、PARCO）', 'D10_new2', '片中冇影到松坂屋外觀，截圖為本館5F Pokemon Center。', '否'),
 ('V085', 'ちいかわらんど 名古屋パルコ店', 'Chiikawa Store（吉伊卡哇樂園名古屋PARCO店）', 'IP專賣店', '', '未提及', '主持列為PARCO必去卡通店之一', '01:08', '裡面有Chiikawa Store', 'D10_new3', '東館3F Kiddy Land複合店內（2025-04-25移設重開）；同 V032 係同一間店。截圖見吉伊卡哇角色模型。'),
 ('V085', 'miffy style 名古屋パルコ店', 'Miffy專賣店', 'IP專賣店', '', '未提及', '主持列舉店名，冇入內拍攝', '01:10', 'Miffy', 'D10_new4', '東館3F Kiddy Land複合店內，2025-04-25開幕（外部核實）。截圖為PARCOエンタPARK樓層指南。', '否'),
 ('V085', 'スヌーピータウンショップ 名古屋パルコ店', 'Snoopy Town Shop', 'IP專賣店', '', '未提及', '主持列舉店名，冇入內拍攝', '01:12', 'Snoopy', 'D10_new5', '東館3F Kiddy Land複合店內，名古屋市內第2間（外部核實）。截圖為樓層指南。', '否'),
 ('V085', 'リラックマストア＆すみっコぐらしshop 名古屋パルコ店', '角落生物（連鬆弛熊）專賣店', 'IP專賣店', '', '未提及', '主持列舉「角落生物」，冇入內拍攝', '01:11', '角落生物', 'D10_new6', '東館3F Kiddy Land複合店內，與鬆弛熊店合併經營（外部核實）。截圖為樓層指南。', '否'),
 ('V085', 'アニメイト名古屋パルコ', 'Animate名古屋PARCO店', '動漫專賣店', '', '未提及', '主持列舉店名，冇入內拍攝', '01:14', 'Animate等店舖', 'D10_new7', '東館4F，2026-11-13移至鄰近區劃擴大重開，營業時間10:00–20:00（animate官方，2026-12-11查）。截圖為樓層指南。', '否'),
 ('V085', 'キデイランド 名古屋パルコ店', 'Kiddy Land大型複合店（東館3F全層）', 'IP專賣店', '', '未提及', '主持話鍾意卡通絕對唔可以錯過PARCO，記得去看看', '01:16', '記得去看看', 'D10_new8', '2025-04-25開幕，東館3F全層約726㎡，集合ちいかわらんど、Snoopy Town、miffy style、角落生物、コウペンちゃん等（外部核實）。'),
 ('V086', 'サカエチカ 東通路・西通路', '地下街小店群', '地下街', '', '未提及', '主持話裡面有很多不同的小店可以逛', '01:22', '裡面有很多不同的小店可以逛', 'D10_new9', '畫面可見tutuanna GRANDE等店舖；主持冇逐間介紹。'),
 ('V086', 'サカエチカ', '榮站直結地下街（連接周邊商場）', '地下街', '', '未提及', '主持將地下街列為榮站商圈必去地方之一', '01:20', '榮站亦設有大型地下街', 'D10_new10', ''),
 ('V087', '水の宇宙船', '水之宇宙船玻璃天台', '展望設施', '', '未提及（入場免費，外部核實）', '主持話太空船造型玻璃天台很特別，係必到景點', '01:36', '這裡有一個太空船造型的玻璃天台，很特別的', 'D10_new11', '開放時間10:00–21:00（片中告示牌亦有標示）；2026-11-04至2027-04-30閉館維修。'),
 ('V087', 'どんぐり共和国 名古屋店', '吉卜力周邊專賣店（橡子共和國）', 'IP專賣店', '', '未提及', '主持列舉地下層店舖例子，冇入內拍攝', '01:45', '例如吉卜力周邊專賣店', 'D10_new12', '位於綠洲21 B1F（外部核實）；截圖為樓層指南。', '否'),
 ('V087', 'ハリー・ポッター マホウドコロ栄公園店', 'Harry Potter專賣店', 'IP專賣店', '', '未提及', '主持列舉地下層店舖例子，冇入內拍攝', '01:47', 'Harry Potter專賣店等等', 'D10_new13', '位於綠洲21 B1F，營業時間10:00–21:00（外部核實）；截圖見店舖海報。', '否'),
 ('V087', 'ガチャガチャの森 オアシス21店', '扭蛋專門店 Gachagacha no mori', '扭蛋店', '', '未提及', '主持冇口頭提及，畫面影到店面', '01:49', '（畫面：Gachagacha no mori店面）', 'D10_new14', '主持旁白講緊「去榮站記住去看看」，冇介紹呢間店；店名由招牌確認。', '否'),
 ('V088', 'スカイデッキ・スカイバルコニー', '展望台（90m室內＋100m戶外）', '展望台', 1300, '未提及（外部參考：大人¥1,300、小中學生¥800，官方資料2026-12-11查；夜間活動期大人¥1,800）', '主持只列為景點例子，冇上展望台', '02:00', '例如名古屋中部電力塔', 'D10_new15', '截圖為塔身全景；主持冇入內。', '否'),
 ('V089', '久屋大通公園', '久屋大通公園散步', '公園', '', '未提及（免費）', '主持列為榮站商圈可以一次過逛嘅景點', '02:04', '（畫面標示：久屋大通公園 Hisaya-odori Park）', 'D10_new16', '截圖為公園指南牌。'),
 ('V089', 'RAYARD Hisaya-odori Park ミズベヒロバ', '水景廣場與沿街餐廳商店', '商業設施', '', '未提及', '主持冇口頭介紹，畫面影到水景同餐廳', '05:44', '（片尾回顧畫面：水景廣場及SUKHONTHA餐廳）', 'D10_new17', '截圖為片尾回顧鏡頭；設施名為外部核實。'),
 ('V090', 'Sky-Boat 観覧車', '摩天輪乘車（一圈約15分鐘）', '摩天輪', 600, '未提及（外部參考：每位¥600、3歲以下免費，NAVITIME 2026-12-11查；舊價¥500）', '主持話係大型地標，可以一次過逛，冇乘搭', '02:11', '以及大型地標摩天輪，大家都可以一次過逛逛', 'D10_new18', '', '否'),
 ('V090', 'Sky-Boat ライトアップ', '摩天輪夜間燈飾', '夜景', '', '未提及', '主持夜晚拍攝，話榮商圈絕對可以滿足購物慾望', '02:21', '絕對可以滿足你各種購物需求', 'D10_new19', '截圖為夜間燈飾全景。'),
 ('V091', 'ドン・キホーテ栄本店', '唐吉訶德榮本店（24小時）', '綜合折扣店', '', '未提及', '主持列為榮商圈購物點，冇入內逛', '02:15', '而在摩天輪正對面還設有唐吉訶德旗艦店', 'D10_new20', '截圖夜景左邊黃色招牌為唐吉訶德大樓；「旗艦店」為主持講法，官方店名係榮本店。', '否'),
 ('V092', '懷舊玩具店', '懷舊玩具店', '玩具店', '', '未提及', '主持列舉店舖類型，冇入內買嘢', '02:48', '例如有懷舊的玩具店', 'D10_new21', '主持冇講具體店名。', '否'),
 ('V092', '古著店', '古著店', '服裝店', '', '未提及', '主持列舉店舖類型', '02:50', '古著店', 'D10_new22', '主持冇講具體店名。', '否'),
 ('V092', '電器店', '電器店', '電器店', '', '未提及', '主持列舉店舖類型', '02:52', '電器店', 'D10_new23', '主持冇講具體店名。', '否'),
 ('V092', '精品店', '精品店', '精品店', '', '未提及', '主持列舉店舖類型', '02:53', '精品店', 'D10_new24', '主持冇講具體店名。', '否'),
 ('V092', '日式小吃店', '日式小吃攤檔', '小食', '', '未提及', '主持列舉，畫面影到鯛魚燒店等攤檔，冇試食', '02:55', '以及很多日式小吃店', 'D10_new25', '截圖招牌「天然鯛燒」；主持冇講店名、冇試食，價錢未提及。', '否'),
 ('V092', '大須招き猫', '大須招財貓像', '地標', '', '未提及（免費）', '主持冇口頭提及，畫面影到招財貓像', '03:03', '亦能讓你深入感受當地的文化氣氛', 'D10_new26', '位於商店街ふれあい広場（外部資料）；主持旁白講緊文化氣氛。'),
 ('V093', '大須観音 本堂', '大須觀音本堂', '寺廟', '', '未提及（免費參拜，外部核實）', '主持到訪外觀，話非常推薦、係名古屋特有', '03:06', '所以我非常推薦大家要到這商店街看看，是名古屋特有的', 'D10_new27', '主持冇入內參拜；評價係針對大須一帶整體。'),
 ('V093', '大須観音 骨董市', '每月18日及28日市集', '市集', '', '未提及', '主持冇提及市集', '03:12', '是名古屋特有的', 'D10_new28', '市集日期為外部資料（V051記錄），主持冇介紹。', '否'),
 ('V094', 'ロフト名古屋', 'Loft名古屋店（已隨百貨結業）', '生活雜貨店', '', '未提及', '主持列舉店名，冇入內拍攝', '03:35', '裡面有Loft', 'D10_new29', '百貨已於2026-02-28結業。', '否'),
 ('V094', '無印良品 名鉄百貨店', 'MUJI無印良品（已隨百貨結業）', '生活雜貨店', '', '未提及', '主持列舉店名，冇入內拍攝', '03:36', 'Muji', 'D10_new30', '百貨已於2026-02-28結業。', '否'),
 ('V095', 'ハンズ名古屋店', 'TOKYU HANDS（ハンズ名古屋店）', '生活雜貨店', '', '未提及', '主持列舉店名，冇入內拍攝', '03:40', 'TOKYU HANDS', 'D10_new31', '位於JRセントラルタワーズ5–11F；預定2027年1月閉店（外部資料）。', '否'),
 ('V095', 'ビックカメラ 名古屋JRゲートタワー店', 'BIC CAMERA', '電器店', '', '未提及', '主持列舉店名（字幕寫BIG CAMERA），冇入內拍攝', '03:42', 'BIG CAMERA', 'D10_new32', '實際位於JRゲートタワー9–10F，唔喺高島屋百貨入面（外部核實）。', '否'),
 ('V095', 'ユニクロ 名古屋店', 'UNIQLO', '服裝店', '', '未提及', '主持列舉店名，冇入內拍攝', '03:43', 'UNIQLO', 'D10_new33', '實際位於JRゲートタワー11F（外部核實）。', '否'),
 ('V095', 'ジーユー 名古屋ゲートタワー店', 'GU', '服裝店', '', '未提及', '主持列舉店名，冇入內拍攝', '03:44', 'GU', 'D10_new34', '實際位於JRゲートタワー11F（外部核實）。', '否'),
 ('V096', '麦わらストア 名古屋店', 'OnePiece專賣店（麥草商店）', 'IP專賣店', '', '未提及', "主持入內拍攝，列為Pass'e必去店", '03:49', 'OnePiece', 'D10_new35', '截圖見路飛模型；商場已於2026-02-28結業。'),
 ('V096', '一番くじ', '一番賞', '抽獎商品店', '', '未提及', '主持列舉，畫面影到店內', '03:50', '一番賞', 'D10_new36', '商場已結業；主持冇講具體店名。'),
 ('V096', 'タワーレコード名古屋近鉄パッセ店', 'TOWER RECORDS', '唱片店', '', '未提及', '主持列舉店名，畫面影到招牌', '03:51', 'TOWER RECORDS', 'D10_new37', '商場已結業。', '否'),
 ('V096', '少女服裝品牌', '少女服裝品牌店舖', '服裝店', '', '未提及', '主持話有少女服裝品牌，畫面影到商場走廊', '03:54', '以及一些少女服裝品牌等等', 'D10_new38', '主持冇講具體品牌名；商場已結業。'),
 ('V097', '名古屋・驛麺通り', '各地拉麵選擇（指南牌）', '拉麵街', '', '未提及', '主持推薦休息時去，話有很多不同拉麵選擇', '04:10', '裡面有很多不同的拉麵選擇', 'D10_new39', '主持冇試食；截圖為餐牌燈箱。', '否'),
 ('V097', '一風堂 名古屋驛麺通り店', '一風堂（博多拉麵）', '拉麵', '', '未提及', '主持冇逐間介紹', '04:14', '記住去看看', 'D10_new40', '店名外部核實：驛麵通內一風堂，11:00–22:00（L.O.21:30）。主持冇試食。', '否'),
 ('V097', 'なご家', 'なご家（名古屋拉麵）', '拉麵', '', '未提及', '主持冇逐間介紹', '04:16', '記住去看看', 'D10_new41', '店名外部核實：以名古屋交趾雞湯底為賣點嘅名古屋拉麵店（JR東海官方資料）。主持冇試食。', '否'),
 ('V098', 'ららぽーと名古屋みなとアクルス 店舗', '超過200間店舖', '購物中心', '', '未提及', '主持話店舖大間、貨品齊、逛得非常舒適', '04:30', '擁有超過200間店舖，而且店舖又好大間', 'D10_new42', '截圖見mont-bell等店舖；官方約206間店。'),
 ('V098', 'LaLa Kitchen フードコート', '美食廣場Food Court', '美食廣場', '', '未提及', '主持話一家人可以試不同嘅嘢，冇試食', '04:42', '而且商場內亦設有Food Court，一家人可以試不同的東西', 'D10_new43', '美食廣場位於1F/3F（官方資料）；主持冇試食，價錢未提及。', '否'),
 ('V098', 'うんこミュージアム NAGOYA', 'Unko Museum名古屋（便便博物館）', '體驗設施', '', '未提及', '主持話今次見到嘅展覽都幾特別，哈哈笑，冇入內參觀', '04:52', '今次我見到的都幾特別，哈哈', 'D10_new44', '更正：唔係期間限定展覽，係2025年5月開幕嘅常設體驗設施（愛知縣首間，三井不動產資料）；主持只影到宣傳牌同UNKO CLOCK。入場費片中未提及。', '否'),
 ('V098', 'GLOBAL WORK等大型店舖', '大型服裝店舖（GLOBAL WORK等）', '服裝店', '', '未提及', '主持話唔去Outlet或一家大細出行非常推薦Lalaport', '04:56', '所以大家如果不去Outlet，或者一家大細出行', 'D10_new45', '截圖見GLOBAL WORK店面；主持冇逐間介紹。'),
 ('V099', '三井アウトレットパーク ジャズドリーム長島', '日本規模最大級Outlet', 'Outlet', '', '未提及', '主持話係日本規模最大Outlet之一，Shopping必去', '05:15', '這是日本規模最大的Outlet之一', 'D10_new46', '約300間店（V021記錄）；主持今次冇介紹個別品牌。'),
 ('V099', '名古屋からの直通バス', '名古屋直通車交通', '交通', '', '未提及', '主持話由名古屋前往非常方便，有直通車', '05:21', '由名古屋前往其實亦非常方便，是有直通車', 'D10_new47', '截圖為近鐵列車；主持話之前拍過由名古屋站去Outlet嘅詳細交通片。實際路線以官方為準。'),
 ('V100', '長島温泉 湯あみの島', '長島溫泉（湯浴之島）', '溫泉', '', '未提及', '主持推薦補充體力，今次冇入內浸', '05:38', 'Outlet隔離還有一個長島溫泉度假村，方便大家補充體力再血拼多一天', 'D10_new48', '湯浴之島詳情見V029（另一條片主持親身去過）；今次只影度假村拱門。', '否'),
 ('V100', 'ナガシマスパーランド', '長島Spa Land遊樂園', '遊樂園', '', '未提及', '主持冇口頭介紹，畫面影到過山車', '05:34', '另外，如果大家想行耐點', 'D10_new49', '設施名外部核實；主持冇入內遊玩。', '否'),
 ('V101', '入場無料（飲食・物販・遊具は有料）', '免費入場（飲食購物遊具另計）', '票價', '', '入場無料（描述欄同官方資料一致）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報①：巨大ツリーと屋台が集結！本場ヨーロッパのXmas気分 12/4(金)～12/25(金)', 'D11_new0', '平日16:00–21:00、土日11:00–21:00、12/24–25 14:00–21:00。エンゼル広場有「午後の紅茶」限定店同可麗餅專門店（外部核實）。', '否'),
 ('V101', 'メリーゴーラウンド（復活）', '旋轉木馬（今年復活）', '亮點', 500, '¥500／次（外部核實：nagoyaevent.com，2026-12-11查；未就學兒童須成人陪同，陪同者¥300；「ふわふわサンタ」同價¥500）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '描述欄：今年はメリーゴーラウンドも復活！', 'D11_new1', '德國工匠手製旋轉木馬。聖誕老人合照喺土日同12/24–25（外部核實）。', '否'),
 ('V102', 'ラグナシア入園券（大人・中學生以上）', 'Lagunasia入園券（成人）', '票價', 2300, '¥2,300起（外部核實：るるぶ&more／Walkerplus，2026-12-11查；小學生¥1,300起、幼児3歲以上¥800、3歲未滿無料；日子唔同價錢唔同，聖誕期間可達¥2,900）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報②：光に包まれる幻想的な空間！光と水の幻想的な世界 11/8(日)～2027/4/4(日)；描述欄：別途入園券が必要', 'D11_new2', '燈飾本身觀覽無料，入園券包埋燈飾同表演。', '否'),
 ('V102', '青の宮殿／マツケン★イルミランド／クリスマスツリー・マーケット', '青之宮殿／松平健燈飾樂園／聖誕樹市集', '亮點', '', '未提及（包喺入園券內）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '描述欄：青の宮殿は1/3まで、マツケン★イルミランドは2/14まで、クリスマスツリー・マーケットは2/28まで', 'D11_new3', '各演出期間唔同：青の宮殿至2027-01-03、マツケン★イルミランド至02-14、聖誕樹市集至02-28（描述欄；マツケン期間經PR TIMES核實）。', '否'),
 ('V103', 'S席（4列目以降）', 'S席（第4排起）', '票價', 5890, '¥5,890／人（描述欄「協賛席5,890円～」同官方資料一致；SS席¥9,680、G席¥13,850、展望Cエリア¥5,890）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報③：音楽と花火が織りなす冬のクリスマス花火 12/26(土)；描述欄：協賛席5,890円～、ペア席50,000円', 'D11_new4', '未就學兒童每位成人可抱1名免費，要座位另購票。', '否'),
 ('V103', 'ペアシート（2名・リクライニングチェア）', '雙人座（2人 reclining 椅）', '票價', 50000, '¥50,000／2人（描述欄同官方資料一致）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '描述欄：協賛席5,890円～、ペア席50,000円 ※会場内はチケット必須', 'D11_new5', '外部資料指ペアシート、G席、展望Cエリア已售罄（nagoyaevent.com，2026-12-11查），買飛前查官方售票頁。', '否'),
 ('V104', '入園料（大人）', '入園費（成人）', '票價', 700, '¥700（外部核實：Aichi Now，2026-12-11查；小・中學生¥300、65歲以上¥560、小學生未滿無料）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報④：光と音のイルミネーション！特定日には花火ショーも 11/21(土)～2027/1/11(月・祝)；描述欄：入園料が必要', 'D11_new6', '夜間延長營業唔另收費，日間入園可留到夜晚。', '否'),
 ('V104', 'ウィンター花火ショー', '冬日煙花表演', '場次', '', '未提及（包喺入園料內）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '描述欄：12月の花火開催日 5・6・12・13・19・20・24～30日、花火は20:00～、荒天中止。2027/1/2・3は19:20～', 'D11_new7', '指定日先有：12月5・6・12・13・19・20・24–30日20:00開始（約10分），2027-01-02・03係19:20；荒天中止。燈飾點燈16:30至閉園（外部核實）。', '否'),
 ('V105', 'イルミネーション観覧（無料）', '燈飾觀賞（免費）', '票價', '', '無料（官方資料核實）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報⑤：ツインアーチ138が輝く！12か所を巡る光の物語 11/21(土)～12/30(水) 2027/1/2(土)・3(日)', 'D11_new8', '點燈17:00–21:00；12/31同1/1唔舉行。', '否'),
 ('V105', 'ツインアーチ138展望階', 'Twin Arch 138展望層', '亮點', 500, '高校生以上¥500（外部核實：Walkerplusイルミガイド，2026-12-11查；小・中學生¥200、未就學兒童無料）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報⑤：ツインアーチ138が輝く！', 'D11_new9', '上展望層可俯瞰成個園區燈飾同夜景。', '否'),
 ('V106', 'シンボルツリー2本（観覧無料）', '兩棵象徵聖誕樹（免費觀賞）', '亮點', '', '観覧無料（描述欄同官方資料一致）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報⑥：赤と白のシンボルツリー！空港を彩る特別なXmas 11/7(土)～12/25(金)', 'D11_new10', '第1ターミナル4Fイベントプラザ6:00–22:30；フライト・オブ・ドリームズ2F有星型タイムカプセルツリー。', '否'),
 ('V106', 'クリスマスマーケット（第1ターミナル4F）', '機場聖誕市集（第1航廈4F）', '場次', '', '未提及（描述欄冇提，官方資料核實有呢個市集）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '（描述欄未提及；中部國際空港官方頁核實）', 'D11_new11', '2026-11-20至12-25、10:00–20:00，第1ターミナル4Fイベントプラザ（外部核實：centrair.jp，2026-12-11查）。', '否'),
 ('V107', 'イルミネーション鑑賞（無料・約17万球）', '燈飾觀賞（免費・約17萬球LED）', '票價', '', '無料（外部核實；描述欄冇寫價錢）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報⑦：約17万球の光が輝く！名古屋港の冬の夜景 12/4(金)～12/25(金)', 'D11_new12', 'JETTY広場有「光の壁」、大聖誕樹同心形裝置；水族館樓梯有藍色燈飾加心形裝置（外部核實）。', '否'),
 ('V107', '点灯式（12/4 18:00）', '點燈儀式（12月4日18:00）', '場次', '', '未提及（免費活動）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '描述欄：12/4は18:00から点灯式予定', 'D11_new13', '首日12/4點燈時間唔同：18:00點燈式、約18:20點燈（外部核實）；其餘日子16:30–21:00。', '否'),
 ('V108', 'プロジェクションマッピング（20分間隔）', '天主閣投影表演（每20分鐘一場）', '場次', '', '観覧無料（描述欄同官方資料一致）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報⑧：清洲城を彩る幻想的な光！プロジェクションマッピング 11/14(土)～12/25(金)', 'D11_new14', '17:00–21:00每20分鐘上映一場（外部核實）；期間中清洲城夜間特別營業至21:00。', '否'),
 ('V108', '清洲城天主閣入場', '清洲城天守閣入場', '票價', 400, '大人¥400、子ども¥200（描述欄同官方資料一致）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '描述欄：イルミネーション観覧無料。清洲城天主閣は大人400円・子ども200円', 'D11_new15', '上天守閣最上層可望燈飾夜景；星期一休館（祝日順延），燈飾本身每日有。', '否'),
 ('V109', 'スカイガーデン入場（無料・10万球超）', 'Sky Garden入場（免費・10萬球以上）', '票價', '', '入場無料（描述欄同官方資料一致）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報⑨：10万球超の白銀の森！名駅の天空イルミネーション 11/11(水)～12/25(金)', 'D11_new16', '高4米主聖誕樹、可坐上去影相嘅「光の馬車」等打卡位（外部核實）。', '否'),
 ('V109', 'ライトアップ時間（12月16:30～23:00）', '點燈時間（12月16:30–23:00）', '場次', '', '未提及（免費）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '描述欄：12月は16:30～23:00点灯', 'D11_new17', '花園本身11:00–23:00開放；11月點燈17:00起，12月提早16:30；荒天可能關閉。', '否'),
 ('V110', 'イルミネーション観覧（無料）・光と音のショー', '燈飾觀賞（免費）・光與音表演', '票價', '', '入場無料（描述欄同官方資料一致）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報⑩：星空の光と巨大ツリー！流れ星スイッチも登場 12/1(火)～2027/1/11(月・祝)；描述欄：音楽に合わせた光のショーも楽しめます', 'D11_new18', '點燈17:00–23:00，光與音表演每日17:00–21:00。', '否'),
 ('V110', '流れ星スイッチ', '流星開關（互動裝置）', '亮點', '', '未提及（免費體驗）', '清單式推介，主持冇親身去（全片係一張靜態海報圖加背景音樂，冇旁白）', '00:03', '海報⑩：流れ星スイッチも登場', 'D11_new19', '今年新裝置：㩒大屋根広場觸控面板，頭頂會有流星劃過（外部核實）。', '否'),
 ('V111', '巨大クリスマスツリー（本物のモミの木）', '巨大聖誕樹（真冷杉木）', '亮點', '', '入場無料，會場中央（エディオン久屋広場）', '主持初日夜親身到場拍攝；字幕「夜空に輝くクリスマスツリー」', '00:20', '夜空に輝くクリスマスツリー（燒錄字幕）', 'D12_new0', '高約8米真モミの木（外部核實：サカエ経済新聞，2026-12-11查），オーナメント同燈飾裝飾，係會場象徵。', '是'),
 ('V111', 'フォトドーム', 'Photo Dome 影相圓頂', '亮點', '', '未提及（影相位，片中冇講收費）', '主持親身到場；字幕「フォトドームは大人気の撮影スポット」「皆さんドームの中でも記念写真を撮ってました」', '02:15', 'フォトドームは大人気の撮影スポット（燒錄字幕）', 'D12_new1', 'エディオン久屋広場；燈飾圓頂入面有聖誕樹同聖誕老人裝飾，好多人入去影紀念相。', '是'),
 ('V111', 'クリスマスリュージュ＆サンタさんとの記念撮影', '聖誕雪橇影相位＋聖誕老人合照', '體驗', '', '未提及（片中冇講收費）', '主持初日（星期五）到場時冇聖誕老人合照環節，只影咗雪橇影相位；字幕「週末はサンタさんと写真を撮れますよ」', '05:15', '週末はサンタさんと写真を撮れますよ（燒錄字幕）', 'D12_new2', 'エンゼル広場北側、クリスマスリュージュ前。聖誕老人登場：12/6、7、13、14、20、21（11:15／13:00／14:15／15:30／16:45）同12/24、25（14:15／15:30／16:45），每回30–40分、先着50組（影片描述欄，外部核實一致）。', '否'),
 ('V111', 'クリスマスバウンス', '聖誕充氣彈床（聖誕老人屋）', '遊具', 500, '¥500／人（片中字幕確認）', '主持只係路過拍攝，冇玩', '04:50', 'クリスマスバウンス／1人500円です（燒錄字幕）', 'D12_new3', 'エンゼル広場，2025年新登場大型遊具，3歳以上（外部核實：サカエ経済新聞，2026-12-11查）。', '否'),
 ('V111', 'キャンドル制作教室', '蠟燭製作教室', '體驗', 3850, '¥3,850起（外部核實：官方IG／東海テレビ官方頁，2026-12-11查；包ライトアップ付きグラス＋ガラス細工3點，追加配件另計；片中未提及價錢）', '主持只係路過拍攝，冇參加；字幕「キャンドル制作教室がありました」', '04:40', 'キャンドル制作教室がありました（燒錄字幕）', 'D12_new4', 'エンゼル広場。揀聖誕老人／馴鹿／雪人等玻璃細工砌自己嘅蠟燭，製作約20分＋交收約40分，未就學兒童須家長陪同（外部核實）。', '否'),
 ('V111', 'ホットチョコレート（屋台）', '熱朱古力攤檔', '飲食', 800, 'ホットチョコレート¥800、ブラウニーホットチョコ¥1,200、ジンジャーマンミルクティー¥1,200（片中餐牌親眼核實）', '主持冇飲；字幕「ホットチョコなどが大人気です」', '03:15', 'ホットチョコなどが大人気です（燒錄字幕）；餐牌：ホットチョコレート¥800', 'D12_new5', 'エディオン久屋広場屋台。另有グリューワイン（香料熱紅酒）等，餐牌下排有¥700起嘅飲品（字太細未完全確認，唔估）。', '否'),
 ('V111', 'ソーセージ・クリスマスターキー（屋台）', '香腸・聖誕火雞攤檔', '飲食', 1500, '炙りチーズソーセージ5本盛り¥1,500、クリスマスターキー¥1,000（片中餐牌親眼核實）', '主持冇食；字幕「多くの屋台でソーセージを食べれます」', '03:25', '多くの屋台でソーセージを食べれます（燒錄字幕）；餐牌：炙りチーズソーセージ5本盛り¥1,500', 'D12_new6', 'エディオン久屋広場。餐牌另有一項1個¥600，品名睇唔清，唔估。エンゼル広場亦有德國料理屋台（字幕「ドイツ料理を味わえる屋台」，05:00）。', '否'),
 ('V111', 'ベルロ（ベルリンNO.1クラフトビア）', 'Berlo 柏林No.1手工啤酒攤檔', '飲食', 1200, '¥1,200–1,300／400ml（片中餐牌親眼核實）', '主持冇飲；字幕「ベルリンNo.1クラフトビアを飲むことができます」', '03:40', '会場限定上陸「ベルロ」ベルリンNO.1クラフトビア（餐牌）；ベルリンNo.1クラフトビアを飲むことができます（燒錄字幕）', 'D12_new7', 'エディオン久屋広場「ミュンヘンクラシック＆ベルロ」攤檔（外部核實店名），同時賣マイスターヴルスト4種盛り等德國菜。', '否'),
 ('V111', 'スーベニアラーデン（お土産コーナー）', 'Souvenirladen 手信雜貨攤檔', '購物', '', '未提及', '主持路過拍攝，冇買嘢；字幕「クリスマス雑貨などのお土産コーナー」', '02:40', 'クリスマス雑貨などのお土産コーナー（燒錄字幕）', 'D12_new8', 'エディオン久屋広場，招牌寫「Souvenirladen 〜クリスマスギフトコレクション〜」；另有CHRISTMAS ANGEL等雜貨攤。歐洲入口聖誕雜貨、オーナメント、アドベントカレンダー等（外部核實）。', '否'),
 ('V111', '大道芸（パフォーマンス）', '街頭表演', '表演', '', '未提及', '主持喺エンゼル広場睇到表演進行緊；字幕「盛り上がってました」', '05:30', '大道芸（會場告示牌，場次16:30–20:30／11:30–20:30）；盛り上がってました（燒錄字幕）', 'D12_new9', 'エンゼル広場。告示牌場次時間分平日／土日兩組，細字睇唔清邊組打邊組，唔估。', '是'),
 ('V111', '飲食テント・スタンディングスペース', '飲食帳篷＋企位區', '設施', '', '入場無料（飲食另計）', '主持親身行過；字幕「テント内で飲食できますよ」「スタンディングスペースは比較的空いてました」', '03:50', 'テント内で飲食できますよ／スタンディングスペースは比較的空いてました（燒錄字幕）', 'D12_new10', '兩個會場都有座位同企位飲食區，2025年擴大會場後座位增加（外部核實）。初日夜晚唔算好迫（字幕「初日だからか空いてました」指エンゼル広場）。', '是'),
 ('V112', '名物手羽先 白', '招牌手羽先－白（鹽胡椒麻油生炸雞翼）', '雞翼', 1360, '片中價錢卡¥1,360／$67hkd（8本份量，外部餐牌8本¥1,360）', '生炸雞翼，鹽同胡椒加麻油香，皮香脆、肉保持滑溜；主持話「這些其實很難不好吃」', '02:30', '白色是鹽和胡椒（02:04）；聞起來有更多麻油味（02:40，燒錄字幕校正）', 'D13_new0', '三種味道：黑=醬油、白=鹽胡椒、紅=辣椒（02:00–02:07）。', '是'),
 ('V112', '名物手羽先 黒', '招牌手羽先－黑（自家醬油味黑炸雞翼）', '雞翼', 1360, '片中價錢卡¥1,360／$67hkd（8本份量）', '用戶指定項目（醬油味＋黑炸雞翼係同一款）。自家醬油醬汁薄薄包住雞皮，唔會過多醬；主持話醬汁將成隻炸雞翼升華，係全店首選', '03:40', '黑色就是它用這間店的自家醬油（燒錄字幕）；如果要選擇，一定是首選黑炸雞（06:36）', 'D13_new1', '外部資料：黒係甘辛秘製醬（2026-07餐牌）。', '是'),
 ('V112', 'ぼんぼん 紅', '棒棒雞－紅（甜辣醬雞錘）', '雞錘', 690, '片中未提及價錢；外部參考ぼんぼん4本¥690（2026-07餐牌，三色同價）', '用戶指定項目（用戶講甜酸醬，片中主持形容係甜辣、似韓式甜辣醬）。雞錘比雞翼更多汁，咬落有雞汁同雞油', '04:25', '普通生炸的只有鹹辣，這是甜辣（04:29）；好像韓式炸雞的甜辣醬（04:35）', 'D13_new2', 'ぼんぼん即雞錘部位，有黑白紅三色（02:09–02:13）。', '是'),
 ('V112', 'ぼんぼん 黒', '棒棒雞－黑（味噌葱雞錘）', '雞錘', 690, '片中價錢卡¥690／$34hkd', '味噌偏甜唔偏鹹；四款之中主持最唔喜歡呢款，話嗰種醬汁味道唔啱佢，如實記錄唔係推薦', '05:10', '因為這款用味噌和蔥（燒錄字幕）；四款來說我最不喜歡這個（05:29）', 'D13_new3', '同黑手羽先唔同：呢款係味噌，黑手羽先係醬油（05:13）。', '是'),
 ('V113', '金華豚ロースかつ', '金華豚炸豬扒（最貴、最肥）', '炸豬扒', '', '片中未提及確實價錢，主持只話「百幾蚊港幣」；外部餐牌未查到金華豚價，唔估', '全店最貴、最肥，豬味香濃，炸粉超薄；主持首選，話鍾意肥膏嘅直接點金華豚唔使揀', '35:11', '就是它最貴的金華豚（燒錄字幕）；我覺得也是首選金華豚（39:24）', 'D13_new4', '四個人叫四款唔同豬／部位分嚟試（35:02）。', '是'),
 ('V113', '純粋鹿児島黒豚ロースかつ', '鹿兒島黑豚炸豬扒', '炸豬扒', '', '片中未提及價錢；外部參考純粋鹿児島黒豚ロース¥2,600（note.com食評，2026查）', '精選餐牌項目，肉質結實有咬口但唔韌；豬味冇金華豚咁濃', '36:19', '這就是鹿兒島黑豚，這也是精選菜單（36:19–36:22，燒錄字幕校正）', 'D13_new5', '另一款精選豬當日賣晒，冇試到（36:24）。', '是'),
 ('V113', 'ロースかつ', '炸豬扒（最平嗰款）', '炸豬扒', 1800, '片中價錢卡¥1,800／$88hkd', '最抵食，肉質軟熟，已經好食過香港好多；主持話金華豚覺得貴就直接點最平呢款', '37:05', '這款是最抵食的（燒錄字幕）；只有1800日圓，很便宜（39:34）', 'D13_new6', '豬種片中未講明，唔估。', '是'),
 ('V113', 'ヒレかつ', '豬柳炸豬扒（最瘦）', '炸豬扒', '', '片中未提及價錢；外部參考ヒレ¥2,000+稅（2024-11開業餐牌）', '最瘦但肉味最濃，保持軟熟；主持話佢最唔喜歡呢款，覺得比較乾，如實記錄', '38:37', '這應該是豬柳的部位（38:37）；我最不喜歡，因為我覺得是比較乾（38:52）', 'D13_new7', '椰菜沙律醬係主持最驚喜：蒜香帶甜酸，可以買走（38:04–39:48）。截圖係主持講沙律醬嗰陣。', '是'),
 ('V114', 'マスクメロンジュース', '鮮榨蜜瓜汁', '飲品', 1800, '片中價錢卡¥1,800／$88hkd', '新鮮蜜瓜打成，冇添加，口感豐富', '40:38', '一來到當然要先喝它的鮮榨蜜瓜汁（燒錄字幕）', 'D13_new8', '', '是'),
 ('V114', 'フルーツサンドイッチ', '水果三文治', '甜品', 1500, '片中價錢卡¥1,500／74hkd', 'Takano最出名，主持最喜歡呢款：麵包軟濕潤帶鹹香，cream綿滑入口即溶，咸甜交錯', '41:06', 'Takano最出名的都是它的水果三文治（燒錄字幕）；最喜歡是三文治（42:58）', 'D13_new9', '', '是'),
 ('V114', '苺のパフェ', '士多啤梨芭菲', '甜品', '', '片中未提及價錢；外部參考季節士多啤梨芭菲約¥2,860（2026-12 PR Times，唔係同一款，僅供參考）', '賣相超靚有雕花，士多啤梨雪糕包住雲呢拿雪糕，口感複雜；4月士多啤梨唔算最甜嗰陣', '41:43', '超漂亮 有雕花（燒錄字幕）；好神奇 口感很複雜（42:01）', 'D13_new10', '品名片中未講明，士多啤梨芭菲係按內容描述。', '是'),
 ('V114', 'フルーツパフェ', '水果芭菲', '甜品', 1900, '片中價錢卡¥1,900／$94hkd', '所有配料都唔一樣，有熱情果、蜜糖味；主持推薦行到攰嚟食', '42:28', '它所有配料都不一樣（燒錄字幕）；推薦大家來吃（42:49）', 'D13_new11', '', '是'),
 ('V115', '青うなぎ丼（愛知県産）', '愛知縣產青鰻鰻魚飯（最貴）', '鰻魚飯', 8140, '片中字幕「這一個要¥8140日圓」，主持話約HK$400', '最貴最出名，醬汁唔太鹹唔太甜，有日本醬燒香，外脆內軟、肉質幼細；主持話最貴嗰個最好食，貴得有道理', '56:12', '愛知縣產的青鰻（燒錄字幕）；因為這一個要¥8140日圓（56:18）', 'D13_new12', '第二層仲有鰻魚（57:42）。確實品名片中未講明，青鰻丼係按內容描述。', '是'),
 ('V115', 'うなぎ丼', '鰻魚丼（最便宜）', '鰻魚飯', 4910, '片中價錢卡¥4,910／$242hkd', '最便宜嗰款已經好好食，但肉質散啲、骨多啲，香港都可能食到呢個質素', '57:55', '當然要吃最便宜的（燒錄字幕）；便宜的其實已經很好吃（58:15）', 'D13_new13', '', '是'),
 ('V115', '一本うなぎ丼', '一本鰻丼（原條）', '鰻魚飯', 5840, '片中價錢卡¥5,840／$288hkd', '原條上，炭燒味重啲、邊位脆；肉冇青鰻咁厚', '58:32', '我們還點了這款原條的（燒錄字幕）；這隻炭燒味重很多（58:49）', 'D13_new14', '', '是'),
 ('V115', 'ひつまぶし', '鰻魚茶漬飯（ひつまぶし）', '鰻魚飯', '', '片中未提及價錢；外部參考上ひつまぶし¥5,640（JR東海ツアーズ，2025-12）', '鰻魚切到一絲絲方便茶漬，湯底偏濃；主持鍾意湯泡飯感覺，但個人都係鍾意傳統食法多啲', '59:12', '茶漬飯真的是整個鰻魚 切成一絲絲（燒錄字幕）；我還是喜歡傳統的吃法（59:56）', 'D13_new15', '', '是'),
 ('V116', 'ゴディバ監修 オペラチョコレートフラッペ', 'GODIVA監修 Opera朱古力沙冰（歌劇院蛋糕風味）', '飲品／沙冰', 460, '含稅¥460（未稅¥426）；片中燒錄字幕「連稅460日圓 這個價太犯規！」＋caption 售價460日圓，官方新聞稿核實一致（2026-12-13查）', '主持親身試飲，大讚：朱古力味濃郁又唔特別甜，有食高級朱古力甜品嘅感覺，exactly GODIVA軟雪糕嘅味道（一模一樣），仲有雪糕質感，便利店飲到呢個水準超正，¥460 呢個價太犯規', '00:15', '連稅460日圓 這個價太犯規！（燒錄字幕）；旁白：最近在日本的朋友一定要試試這杯GODIVA的朱古力沙冰', 'D14_new0', 'FamilyMart 45周年「ファミマとコラボ祭」聯乘商品，GODIVA Japan 監修，以法式 Opera Cake 為靈感三層構造：天面朱古力脆面淋醬、朱古力×杏仁冰沙（雪糕）、底層微苦 Espresso 醬（官方新聞稿＋caption 核實一致）。2026-09-01 起全日本發售，數量限定，結束日期未公佈。', '是'),
 ('V116', 'FAMIMA CAFE フラッペの作り方（揉んでからミルク注入）', '製作方法：先捏鬆杯身，再用咖啡機注入牛奶', '體驗／貼士', '', '已包喺沙冰售價¥460入面，唔使另外俾錢', '主持親身示範：記得一定要先捏鬆杯冰，越捏越綿密，注入牛奶攪拌後沙冰質感更加綿密順滑', '00:07', '記得一定要先捏鬆杯冰！越捏越綿密（燒錄字幕）；caption：從冰櫃拿去付款後，放入咖啡機前切記要先將杯身「捏鬆」', 'D14_new1', '步驟：冰櫃攞杯→收銀付款→揭蓋捏鬆杯身冰沙→放入 FAMIMA CAFE 機揀「フラッペ」注入牛奶→攪勻飲。機身畫面亦有日文提示「必ず蓋を開けて揉んでからお入れください」（一定要開蓋捏鬆先放入），截圖親眼核實。', '是'),
 ('V117', '薬用リンクルスムースアイクリーム', '藥用撫紋眼霜 20g', '商品', 2490, '含稅¥2,490（官方Instagram 2026-11-27帖文核實，2026-12-14查）', '清單推薦（未親身試）：菸鹼醯胺，撫紋＋淡斑預防', '非影片・2026-12-14', '官方IG帖文（2026-11-27）：薬用リンクルスムースアイクリーム 20g 消費税込2,490円', 'D15_new0', '清單原名「薬用リンクルケア アイクリーム」係舊／錯名，現行名係薬用リンクルスムースアイクリーム。清單話香港冇得賣，未核實。', '否'),
 ('V117', 'ローズヒップオイル', '玫瑰果油 50ml', '商品', '', '未提及（現行官方商品頁未搵到，售價同是否仍在售未核實，唔估價）', '清單推薦（未親身試）：夜晚用', '非影片・2026-12-14', '清單講法：夜晚 retinol 後搽面頰＋頸（未親身試，效果未核實）', 'D15_new1', '舊資料曾見約¥1,490–¥1,500，但唔夠新，唔當現行價。去到店內先確認仲有冇得賣同價錢。', '否'),
 ('V117', 'エイジングケア化粧水', 'Aging Care 抗老化妝水 300mL', '商品', 2290, '¥2,290（官方商品頁核實，2026-12-14查）', '清單推薦（未親身試）：冬天夜晚用，話夠潤', '非影片・2026-12-14', '官方商品頁：エイジングケア化粧水 300mL ¥2,290', 'D15_new2', '清單原名「エイジングケアプレミアム化粧液」，現行名已變做エイジングケア化粧水，認住新名。', '否'),
 ('V117', '発酵導入美容液', '發酵導入美容液 50mL', '商品', 1990, '¥1,990／50mL（官方Threads 2026-12-13帖文核實，2026-12-14查）', '清單推薦（未親身試）：化妝水前用，話幫吸收', '非影片・2026-12-14', '官方Threads帖文（2026-12-13）：発酵導入美容液 50mL ¥1,990；官方產品說明：米糠發酵液65%以上', 'D15_new3', '另有100mL裝¥3,490。化妝水之前用。官方帖文提過網店訂購暫停、各店存貨不同，呢間店存貨未核實。', '否'),
 ('V117', '高濃度美容液 セラミド配合', '高濃度美容液－神經醯胺 30mL', '商品', 2490, '¥2,490（官方商品頁核實，2026-12-14查；清單寫¥1,490係錯）', '清單推薦（未親身試）：冬天保濕', '非影片・2026-12-14', '官方商品頁：高濃度美容液 セラミド配合 30mL ¥2,490（セラミド2%配合）', 'D15_new4', '認住「セラミド配合」，唔好同菸鹼醯胺款撈亂。', '否'),
 ('V117', '高濃度美容液 ナイアシンアミド配合', '高濃度美容液－菸鹼醯胺 30mL', '商品', 2490, '¥2,490（官方商品頁核實，2026-12-14查；清單寫¥1,490係錯）', '清單推薦（未親身試）：提亮／淡斑方向（清單講法，效果未核實）', '非影片・2026-12-14', '官方商品頁：高濃度美容液 ナイアシンアミド配合 30mL ¥2,490', 'D15_new5', '認住「ナイアシンアミド配合」，唔好同神經醯胺款撈亂。', '否'),
 ('V117', '3種の植物オイル ハンドクリーム', '3種植物油護手霜 50g', '商品', 750, '¥750（官方核實，2026-12-14查；清單寫¥1,490係錯，¥1,490係另一款Aging Care護手霜）', '清單推薦（未親身試）：話唔笠，冬天必備', '非影片・2026-12-14', '官方資料：3種の植物オイル ハンドクリーム 50g ¥750', 'D15_new6', '平過清單寫嘅價，唔好拎錯¥1,490嗰款Aging Care護手霜。', '否'),
 ('V117', 'エイジングケアリップエッセンス', 'Aging Care 唇部精華 10g', '商品', '', '未核實（清單寫¥1,290；官方網店曾顯示減價¥990且缺貨，店內價同存貨未核實，唔估價）', '清單推薦（未親身試）', '非影片・2026-12-14', '清單講法：10g／¥1,290，對應エイジングケアリップエッセンス', 'D15_new7', '普通リップエッセンス10.5g ¥890係另一款，唔好撈亂；呢款係深紫色管身「エイジングケア」版。', '否'),
 ('V117', 'レトルトカレー・スープ', '無印咖喱包／即食湯包', '商品', '', '未提及（清單冇指定口味／數量）', '清單推薦（未親身試）：買幾包試下／做手信', '非影片・2026-12-14', '清單講法：無印咖喱包／即食湯包，買幾包試下或者送人', 'D15_new8', '相片係官方店員文章嘅湯咖喱（スープカレー）示例，清單冇指定口味，唔代表要買呢款。', '否'),
 ('V117', '旅行用ボトル・圧縮フェイスマスク', '旅行分裝瓶／壓縮面膜紙', '商品', '', '未提及（清單冇指定款）', '清單推薦（未親身試）', '非影片・2026-12-14', '清單講法：旅行分裝瓶／壓縮面膜紙；話香港成日斷貨（未核實）', 'D15_new9', '相片係官方店員文章嘅面膜紙示例，分裝瓶冇入鏡；清單冇指定款，去到自己揀。', '否'),
 ('V118', '薬用リンクルスムースアイクリーム', '藥用撫紋眼霜 20g', '商品', 2490, '含稅¥2,490（官方Instagram 2026-11-27帖文核實，2026-12-14查）', '清單推薦（未親身試）：菸鹼醯胺，撫紋＋淡斑預防', '非影片・2026-12-14', '官方IG帖文（2026-11-27）：薬用リンクルスムースアイクリーム 20g 消費税込2,490円', 'D15_new0', '清單原名「薬用リンクルケア アイクリーム」係舊／錯名，現行名係薬用リンクルスムースアイクリーム。清單話香港冇得賣，未核實。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', 'ローズヒップオイル', '玫瑰果油 50ml', '商品', '', '未提及（現行官方商品頁未搵到，售價同是否仍在售未核實，唔估價）', '清單推薦（未親身試）：夜晚用', '非影片・2026-12-14', '清單講法：夜晚 retinol 後搽面頰＋頸（未親身試，效果未核實）', 'D15_new1', '舊資料曾見約¥1,490–¥1,500，但唔夠新，唔當現行價。去到店內先確認仲有冇得賣同價錢。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', 'エイジングケア化粧水', 'Aging Care 抗老化妝水 300mL', '商品', 2290, '¥2,290（官方商品頁核實，2026-12-14查）', '清單推薦（未親身試）：冬天夜晚用，話夠潤', '非影片・2026-12-14', '官方商品頁：エイジングケア化粧水 300mL ¥2,290', 'D15_new2', '清單原名「エイジングケアプレミアム化粧液」，現行名已變做エイジングケア化粧水，認住新名。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', '発酵導入美容液', '發酵導入美容液 50mL', '商品', 1990, '¥1,990／50mL（官方Threads 2026-12-13帖文核實，2026-12-14查）', '清單推薦（未親身試）：化妝水前用，話幫吸收', '非影片・2026-12-14', '官方Threads帖文（2026-12-13）：発酵導入美容液 50mL ¥1,990；官方產品說明：米糠發酵液65%以上', 'D15_new3', '另有100mL裝¥3,490。化妝水之前用。官方帖文提過網店訂購暫停、各店存貨不同，呢間店存貨未核實。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', '高濃度美容液 セラミド配合', '高濃度美容液－神經醯胺 30mL', '商品', 2490, '¥2,490（官方商品頁核實，2026-12-14查；清單寫¥1,490係錯）', '清單推薦（未親身試）：冬天保濕', '非影片・2026-12-14', '官方商品頁：高濃度美容液 セラミド配合 30mL ¥2,490（セラミド2%配合）', 'D15_new4', '認住「セラミド配合」，唔好同菸鹼醯胺款撈亂。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', '高濃度美容液 ナイアシンアミド配合', '高濃度美容液－菸鹼醯胺 30mL', '商品', 2490, '¥2,490（官方商品頁核實，2026-12-14查；清單寫¥1,490係錯）', '清單推薦（未親身試）：提亮／淡斑方向（清單講法，效果未核實）', '非影片・2026-12-14', '官方商品頁：高濃度美容液 ナイアシンアミド配合 30mL ¥2,490', 'D15_new5', '認住「ナイアシンアミド配合」，唔好同神經醯胺款撈亂。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', '3種の植物オイル ハンドクリーム', '3種植物油護手霜 50g', '商品', 750, '¥750（官方核實，2026-12-14查；清單寫¥1,490係錯，¥1,490係另一款Aging Care護手霜）', '清單推薦（未親身試）：話唔笠，冬天必備', '非影片・2026-12-14', '官方資料：3種の植物オイル ハンドクリーム 50g ¥750', 'D15_new6', '平過清單寫嘅價，唔好拎錯¥1,490嗰款Aging Care護手霜。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', 'エイジングケアリップエッセンス', 'Aging Care 唇部精華 10g', '商品', '', '未核實（清單寫¥1,290；官方網店曾顯示減價¥990且缺貨，店內價同存貨未核實，唔估價）', '清單推薦（未親身試）', '非影片・2026-12-14', '清單講法：10g／¥1,290，對應エイジングケアリップエッセンス', 'D15_new7', '普通リップエッセンス10.5g ¥890係另一款，唔好撈亂；呢款係深紫色管身「エイジングケア」版。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', 'レトルトカレー・スープ', '無印咖喱包／即食湯包', '商品', '', '未提及（清單冇指定口味／數量）', '清單推薦（未親身試）：買幾包試下／做手信', '非影片・2026-12-14', '清單講法：無印咖喱包／即食湯包，買幾包試下或者送人', 'D15_new8', '相片係官方店員文章嘅湯咖喱（スープカレー）示例，清單冇指定口味，唔代表要買呢款。（後備店：呢間店存貨未核實。）', '否'),
 ('V118', '旅行用ボトル・圧縮フェイスマスク', '旅行分裝瓶／壓縮面膜紙', '商品', '', '未提及（清單冇指定款）', '清單推薦（未親身試）', '非影片・2026-12-14', '清單講法：旅行分裝瓶／壓縮面膜紙；話香港成日斷貨（未核實）', 'D15_new9', '相片係官方店員文章嘅面膜紙示例，分裝瓶冇入鏡；清單冇指定款，去到自己揀。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', '薬用リンクルスムースアイクリーム', '藥用撫紋眼霜 20g', '商品', 2490, '含稅¥2,490（官方Instagram 2026-11-27帖文核實，2026-12-14查）', '清單推薦（未親身試）：菸鹼醯胺，撫紋＋淡斑預防', '非影片・2026-12-14', '官方IG帖文（2026-11-27）：薬用リンクルスムースアイクリーム 20g 消費税込2,490円', 'D15_new0', '清單原名「薬用リンクルケア アイクリーム」係舊／錯名，現行名係薬用リンクルスムースアイクリーム。清單話香港冇得賣，未核實。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', 'ローズヒップオイル', '玫瑰果油 50ml', '商品', '', '未提及（現行官方商品頁未搵到，售價同是否仍在售未核實，唔估價）', '清單推薦（未親身試）：夜晚用', '非影片・2026-12-14', '清單講法：夜晚 retinol 後搽面頰＋頸（未親身試，效果未核實）', 'D15_new1', '舊資料曾見約¥1,490–¥1,500，但唔夠新，唔當現行價。去到店內先確認仲有冇得賣同價錢。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', 'エイジングケア化粧水', 'Aging Care 抗老化妝水 300mL', '商品', 2290, '¥2,290（官方商品頁核實，2026-12-14查）', '清單推薦（未親身試）：冬天夜晚用，話夠潤', '非影片・2026-12-14', '官方商品頁：エイジングケア化粧水 300mL ¥2,290', 'D15_new2', '清單原名「エイジングケアプレミアム化粧液」，現行名已變做エイジングケア化粧水，認住新名。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', '発酵導入美容液', '發酵導入美容液 50mL', '商品', 1990, '¥1,990／50mL（官方Threads 2026-12-13帖文核實，2026-12-14查）', '清單推薦（未親身試）：化妝水前用，話幫吸收', '非影片・2026-12-14', '官方Threads帖文（2026-12-13）：発酵導入美容液 50mL ¥1,990；官方產品說明：米糠發酵液65%以上', 'D15_new3', '另有100mL裝¥3,490。化妝水之前用。官方帖文提過網店訂購暫停、各店存貨不同，呢間店存貨未核實。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', '高濃度美容液 セラミド配合', '高濃度美容液－神經醯胺 30mL', '商品', 2490, '¥2,490（官方商品頁核實，2026-12-14查；清單寫¥1,490係錯）', '清單推薦（未親身試）：冬天保濕', '非影片・2026-12-14', '官方商品頁：高濃度美容液 セラミド配合 30mL ¥2,490（セラミド2%配合）', 'D15_new4', '認住「セラミド配合」，唔好同菸鹼醯胺款撈亂。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', '高濃度美容液 ナイアシンアミド配合', '高濃度美容液－菸鹼醯胺 30mL', '商品', 2490, '¥2,490（官方商品頁核實，2026-12-14查；清單寫¥1,490係錯）', '清單推薦（未親身試）：提亮／淡斑方向（清單講法，效果未核實）', '非影片・2026-12-14', '官方商品頁：高濃度美容液 ナイアシンアミド配合 30mL ¥2,490', 'D15_new5', '認住「ナイアシンアミド配合」，唔好同神經醯胺款撈亂。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', '3種の植物オイル ハンドクリーム', '3種植物油護手霜 50g', '商品', 750, '¥750（官方核實，2026-12-14查；清單寫¥1,490係錯，¥1,490係另一款Aging Care護手霜）', '清單推薦（未親身試）：話唔笠，冬天必備', '非影片・2026-12-14', '官方資料：3種の植物オイル ハンドクリーム 50g ¥750', 'D15_new6', '平過清單寫嘅價，唔好拎錯¥1,490嗰款Aging Care護手霜。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', 'エイジングケアリップエッセンス', 'Aging Care 唇部精華 10g', '商品', '', '未核實（清單寫¥1,290；官方網店曾顯示減價¥990且缺貨，店內價同存貨未核實，唔估價）', '清單推薦（未親身試）', '非影片・2026-12-14', '清單講法：10g／¥1,290，對應エイジングケアリップエッセンス', 'D15_new7', '普通リップエッセンス10.5g ¥890係另一款，唔好撈亂；呢款係深紫色管身「エイジングケア」版。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', 'レトルトカレー・スープ', '無印咖喱包／即食湯包', '商品', '', '未提及（清單冇指定口味／數量）', '清單推薦（未親身試）：買幾包試下／做手信', '非影片・2026-12-14', '清單講法：無印咖喱包／即食湯包，買幾包試下或者送人', 'D15_new8', '相片係官方店員文章嘅湯咖喱（スープカレー）示例，清單冇指定口味，唔代表要買呢款。（後備店：呢間店存貨未核實。）', '否'),
 ('V119', '旅行用ボトル・圧縮フェイスマスク', '旅行分裝瓶／壓縮面膜紙', '商品', '', '未提及（清單冇指定款）', '清單推薦（未親身試）', '非影片・2026-12-14', '清單講法：旅行分裝瓶／壓縮面膜紙；話香港成日斷貨（未核實）', 'D15_new9', '相片係官方店員文章嘅面膜紙示例，分裝瓶冇入鏡；清單冇指定款，去到自己揀。（後備店：呢間店存貨未核實。）', '否'),
 ('V120', '旅行用ボトル・圧縮フェイスマスク', '旅行分裝瓶／壓縮面膜紙', '商品', '', '未提及（清單冇指定款）', '清單推薦（未親身試）', '非影片・2026-12-14', '清單講法：旅行分裝瓶／壓縮面膜紙；話香港成日斷貨（未核實）', 'D15_new9', '相片係官方店員文章嘅面膜紙示例，分裝瓶冇入鏡；清單冇指定款，去到自己揀。（細店：有冇呢啲貨未核實，唔好專程去買清單。）', '否'),
 ('V120', 'レトルトカレー・スープ', '無印咖喱包／即食湯包', '商品', '', '未提及（清單冇指定口味／數量）', '清單推薦（未親身試）：買幾包試下／做手信', '非影片・2026-12-14', '清單講法：無印咖喱包／即食湯包，買幾包試下或者送人', 'D15_new8', '相片係官方店員文章嘅湯咖喱（スープカレー）示例，清單冇指定口味，唔代表要買呢款。（細店：有冇呢啲貨未核實，唔好專程去買清單。）', '否'),
 ('V121', 'ルージュ ディオール 999V ベルベット', 'Rouge Dior 999 Velvet 正紅唇膏', '商品', 6270, '含稅¥6,270（2026-12-14查）', '清單推薦（未親身試）：首選，顯色度高嘅正紅，聖誕約會／食飯都啱', '非影片・2026-12-14', '清單講法：首選 Rouge Dior 999 Velvet，正紅色，顯色度最高', 'D16_new0', 'ベルベット係啞緻（matte）版，另有サテン光澤版，認住999V。試色要試上嘴，唔好只試手臂。（首選專櫃：逐色存貨未核實。）', '否'),
 ('V121', 'ディオール アディクト リップスティック 720 アイコン', 'Dior Addict 720 Icône 深玫瑰紅唇膏', '商品', 5940, '含稅¥5,940；refill ¥4,730（2026-12-14查）', '清單推薦（未親身試）：日常用，深玫瑰紅，唔會太誇張', '非影片・2026-12-14', '清單講法：日常用 Dior Addict 720 Icône，深玫瑰紅', 'D16_new1', 'Addict系列係光澤（shine）質地，同999V啞緻版唔同。試色要試上嘴，唔好只試手臂。（首選專櫃：逐色存貨未核實。）', '否'),
 ('V121', 'ディオール アディクト リップスティック 524 ディオレット', 'Dior Addict 524 Diorette 磚紅豆沙唇膏', '商品', 5940, '含稅¥5,940；refill ¥4,730（2026-12-14查）', '清單推薦（未親身試）：日常用，磚紅豆沙色', '非影片・2026-12-14', '清單原寫765 Diorette；核實後Addict系列Diorette係524（2026-12-14查）', 'D16_new2', '⚠️色號修正：Diorette喺Addict系列係524，唔係清單寫嘅765，去到講765會搵唔到，認住524 ディオレット。（首選專櫃：逐色存貨未核實。）', '否'),
 ('V121', 'ディオール アディクト リップ グロウ 012 ローズウッド', 'Dior Lip Glow 012 Rosewood 潤唇膏', '商品', 4950, '含稅¥4,950（官方商品頁核實，2026-12-14查）', '清單推薦（未親身試）：潤唇打底，玫瑰木色', '非影片・2026-12-14', '清單講法：潤唇打底買012 Rosewood，唔好買001', 'D16_new3', '係有色潤唇膏（tint balm），唔係Lip Glow Oil唇油，唔好拎錯。搽唇膏前薄搽一層等1分鐘打底。（首選專櫃：逐色存貨未核實。）', '否'),
 ('V122', 'ルージュ ディオール 999V ベルベット', 'Rouge Dior 999 Velvet 正紅唇膏', '商品', 6270, '含稅¥6,270（2026-12-14查）', '清單推薦（未親身試）：首選，顯色度高嘅正紅，聖誕約會／食飯都啱', '非影片・2026-12-14', '清單講法：首選 Rouge Dior 999 Velvet，正紅色，顯色度最高', 'D16_new0', 'ベルベット係啞緻（matte）版，另有サテン光澤版，認住999V。試色要試上嘴，唔好只試手臂。（後備專櫃：逐色存貨未核實。）', '否'),
 ('V122', 'ディオール アディクト リップスティック 720 アイコン', 'Dior Addict 720 Icône 深玫瑰紅唇膏', '商品', 5940, '含稅¥5,940；refill ¥4,730（2026-12-14查）', '清單推薦（未親身試）：日常用，深玫瑰紅，唔會太誇張', '非影片・2026-12-14', '清單講法：日常用 Dior Addict 720 Icône，深玫瑰紅', 'D16_new1', 'Addict系列係光澤（shine）質地，同999V啞緻版唔同。試色要試上嘴，唔好只試手臂。（後備專櫃：逐色存貨未核實。）', '否'),
 ('V122', 'ディオール アディクト リップスティック 524 ディオレット', 'Dior Addict 524 Diorette 磚紅豆沙唇膏', '商品', 5940, '含稅¥5,940；refill ¥4,730（2026-12-14查）', '清單推薦（未親身試）：日常用，磚紅豆沙色', '非影片・2026-12-14', '清單原寫765 Diorette；核實後Addict系列Diorette係524（2026-12-14查）', 'D16_new2', '⚠️色號修正：Diorette喺Addict系列係524，唔係清單寫嘅765，去到講765會搵唔到，認住524 ディオレット。（後備專櫃：逐色存貨未核實。）', '否'),
 ('V122', 'ディオール アディクト リップ グロウ 012 ローズウッド', 'Dior Lip Glow 012 Rosewood 潤唇膏', '商品', 4950, '含稅¥4,950（官方商品頁核實，2026-12-14查）', '清單推薦（未親身試）：潤唇打底，玫瑰木色', '非影片・2026-12-14', '清單講法：潤唇打底買012 Rosewood，唔好買001', 'D16_new3', '係有色潤唇膏（tint balm），唔係Lip Glow Oil唇油，唔好拎錯。搽唇膏前薄搽一層等1分鐘打底。（後備專櫃：逐色存貨未核實。）', '否'),
 ('V123', 'ルージュ ディオール 999V ベルベット', 'Rouge Dior 999 Velvet 正紅唇膏', '商品', 6270, '含稅¥6,270（2026-12-14查）', '清單推薦（未親身試）：首選，顯色度高嘅正紅，聖誕約會／食飯都啱', '非影片・2026-12-14', '清單講法：首選 Rouge Dior 999 Velvet，正紅色，顯色度最高', 'D16_new0', 'ベルベット係啞緻（matte）版，另有サテン光澤版，認住999V。試色要試上嘴，唔好只試手臂。（後備專櫃：逐色存貨未核實。）', '否'),
 ('V123', 'ディオール アディクト リップスティック 720 アイコン', 'Dior Addict 720 Icône 深玫瑰紅唇膏', '商品', 5940, '含稅¥5,940；refill ¥4,730（2026-12-14查）', '清單推薦（未親身試）：日常用，深玫瑰紅，唔會太誇張', '非影片・2026-12-14', '清單講法：日常用 Dior Addict 720 Icône，深玫瑰紅', 'D16_new1', 'Addict系列係光澤（shine）質地，同999V啞緻版唔同。試色要試上嘴，唔好只試手臂。（後備專櫃：逐色存貨未核實。）', '否'),
 ('V123', 'ディオール アディクト リップスティック 524 ディオレット', 'Dior Addict 524 Diorette 磚紅豆沙唇膏', '商品', 5940, '含稅¥5,940；refill ¥4,730（2026-12-14查）', '清單推薦（未親身試）：日常用，磚紅豆沙色', '非影片・2026-12-14', '清單原寫765 Diorette；核實後Addict系列Diorette係524（2026-12-14查）', 'D16_new2', '⚠️色號修正：Diorette喺Addict系列係524，唔係清單寫嘅765，去到講765會搵唔到，認住524 ディオレット。（後備專櫃：逐色存貨未核實。）', '否'),
 ('V123', 'ディオール アディクト リップ グロウ 012 ローズウッド', 'Dior Lip Glow 012 Rosewood 潤唇膏', '商品', 4950, '含稅¥4,950（官方商品頁核實，2026-12-14查）', '清單推薦（未親身試）：潤唇打底，玫瑰木色', '非影片・2026-12-14', '清單講法：潤唇打底買012 Rosewood，唔好買001', 'D16_new3', '係有色潤唇膏（tint balm），唔係Lip Glow Oil唇油，唔好拎錯。搽唇膏前薄搽一層等1分鐘打底。（後備專櫃：逐色存貨未核實。）', '否'),
 ('V124', 'KINSHACHIYAKI 金しゃち焼き', '金鯱燒（鯛魚燒形）', '小食', '', '片中字幕稱飛驒牛鯛魚燒，價錢未提及；外部參考金しゃち横丁官方：あずき¥300/カスタード¥350/台湾ミンチ¥400（2026-12-15查）', '主持買嚟食，評價未明言', '2:40', '是飛驢牛鯛魚燒', 'D17_new0', '店名拼法出入：字幕「飛驢牛」應為飛驒牛；實際餡料未確認，唔估。', '是'),
 ('V124', '本丸御殿・展示', '本丸御殿／歷史展示', '景點', '', '門票包含；外部參考官方：觀覧料大人¥1,000（2026-10-01起）', '補歷史課中', '4:40', '補歷史課中', 'D17_new1', '', '是'),
 ('V124', '金鯱グッズ・土産', '金鯱紀念品／手信', '手信', '', '未提及；片中無價錢', '只係睇，冇明言購買', '5:20', '用來保護建築物免受火災的傷害', 'D17_new2', '', '否'),
 ('V125', 'わらじとんかつ（200g）', '草鞋豬排 雙拼（味噌＋醬汁）', '主菜', 2110, '片中餐牌：(200g)¥2,110、單品¥1,470，Half and Half', '見到「得」字就選雙拼，可以食齊兩種口感', '6:20', '見到『得』字，我就選雙拼', 'D17_new3', '', '是'),
 ('V125', 'みそかつ', '味噌豬排', '主菜', '', '未提及；片中無獨立價錢', '送飯真的一流', '7:00', '送飯真的一流', 'D17_new4', '', '是'),
 ('V126', '山中羊羹舗 栗きんとん', '山中羊羹舖 栗金團', '手信', '', '未提及；片中無價錢', '只係經過介紹，大須商店街都應有盡有', '7:40', '大須商店街都應有盡有', 'D17_new5', '', '否'),
 ('V126', 'たい焼き', '鯛魚燒小店', '小食', '', '未提及；片中無價錢，店名未確認', '走著走著，看見鯛魚燒又想吃了', '8:00', '走著走著，看見鯛魚燒又想吃了', 'D17_new6', '', '是'),
 ('V127', '量り売り衣料 ¥1/g・¥2/g', '按克計價區 ¥1/g、¥2/g', '購物', 1, '片中招牌¥2/g、¥1/g，半額標示', '計算產品價格方式好特別，不斷減價', '8:40', '佢地計算產品價格方式好特別', 'D17_new8', '', '是'),
 ('V127', '量り売りバスケット', '一籃衫磅重結帳', '購物', 670, '片中：670円=$36港幣', '成籃670円好抵', '9:20', '670円=$36港幣', 'D17_new9', '', '是'),
 ('V128', '釣り餌・雑貨', '仿真魚餌等雜貨', '購物', 100, '片中無逐件價，一般¥100起', '像這個幾可亂真的魚餌', '9:40', '像這個幾可亂真的魚餌', 'D17_new10', '', '否'),
 ('V128', 'スリッパ', '拖鞋', '購物', 100, '片中無逐件價', '比香港DAISO更便宜（主持講法）', '10:00', '比香港的DAISO更便宜', 'D17_new11', '', '否'),
 ('V129', 'シロノワール', '冰與火（シロノワール）', '甜品', 500, '片中餐牌蛋糕¥500；シロノワール價錢以餐牌為準未逐項確認', '這家早餐店最有名的', '12:05', '這家早餐店最有名的', 'D17_new12', '', '是'),
 ('V129', 'コーヒー・紅茶', '咖啡／紅茶', '飲品', '', '未提及；片中無價錢', '我還是喝紅茶好了', '12:20', '我還是喝紅茶好了', 'D17_new13', '', '是'),
 ('V129', 'シロノワール実食', '冰與火實食', '甜品', '', '未提及；片中無價錢', '真的簡單又好吃', '13:10', '真的簡單又好吃', 'D17_new14', '', '是'),
 ('V130', '店内カウンター', '店內吧枱（約13座）', '環境', '', '未提及', '店舖最多只有十三個座位', '41:50', '店舖最多只有十三個座位', 'D17_new15', '', '是'),
 ('V130', 'ぱいたんらぁめん', '白湯拉麵（低溫叉燒）', '主菜', '', '未提及；片中無價錢；外部參考ぱいたんらぁめん¥1,100（2026-09-29食記，2026-12-15查）', '雞排好嫩滑，兩塊低溫烹調叉燒', '42:20', '和兩塊用低溫烹調方式料理的叉燒', 'D17_new16', '', '是'),
 ('V131', '水の宇宙船 夜景', '水之宇宙船夜景', '景點', 0, '免費', '原來晚上亮了燈', '43:00', '原來晚上亮了燈', 'D17_new17', '', '是'),
 ('V131', '中部電力 MIRAI TOWER 眺望', '由綠洲21眺望名古屋電視塔', '景點', 0, '免費眺望；上塔另收費未試', '名古屋電視塔的最佳欣賞點和攝影點，泳池旁邊好多人在拍倒影', '43:20', '見到泳池旁邊，很多人在拍倒影', 'D17_new18', '', '是'),
 ('V132', 'ソーセージエッグマフィン', '豬柳蛋芝士鬆餅漢堡', '主菜', '', '未提及；片中無價錢', '跟香港熱香餅一樣比較甜', '45:00', '不過就是跟香港的熱香餅一樣，比較甜', 'D17_new19', '', '是'),
 ('V132', 'チキンマックナゲット／ハッシュポテト', '麥樂雞／薯餅', '小食', '', '未提及；片中無價錢', '絕對是早餐必試之選，有黑椒', '45:20', '因為它有黑椒', 'D17_new20', '', '是'),
 ('V133', '剣の宝庫 草薙館', '劍之寶庫草薙館指示牌', '景點', 500, '外部參考大人¥500、宝物館共通¥800（2026-12-15查）', '佐助的草薙神劍', '46:10', '佐助的草薙神劍', 'D17_new21', '', '是'),
 ('V133', '手水舎', '手水舍', '景點', 0, '免費', '三神器就變成日本天皇的象徵', '46:40', '「三神器」就變成日本天皇的象徵', 'D17_new22', '', '是'),
 ('V133', '真柄大太刀 体験', '真柄大太刀體驗（2.67米）', '體驗', 500, '草薙館入館費內', '可惜草薙劍沒有公開展出', '49:20', '可惜草薙劍沒有公開展出', 'D17_new23', '', '是'),
 ('V134', 'ひつまぶし 茶漬け', '鰻魚飯三食：茶漬飯', '主菜', 4950, '片中無明言價錢；外部參考官方ひつまぶし¥4,950（2026-12-15查）', '造成茶漬飯一樣', '51:00', '造成茶漬飯一樣', 'D17_new24', '', '是'),
 ('V134', 'ひつまぶし 実食', '鰻魚飯實食', '主菜', 4950, '同上官方參考價', '鰻魚是外表酥脆，因為會燒得比較濃一點而且有咬口', '51:40', '鰻魚是外表酥脆', 'D17_new25', '', '是'),
 ('V134', 'ひつまぶし 食べ方', '鰻魚飯食法說明', '主菜', '', '未提及', '待會一步步跟大家嘗試；加入紫菜、芥末和蔥等配料', '50:40', '待會一步步跟大家嘗試', 'D17_new26', '', '是'),
 ('V135', 'Tax-Free Counter', '退稅櫃位', '服務', '', '未提及', '只有幾間店要專程去剛剛的櫃位處理退稅，記得買完東西去退稅', '53:20', '只有幾間店要專程去剛剛的櫃位處理退稅', 'D17_new27', '', '是'),
 ('V135', 'ダウンジャケット', '羽絨褸', '購物', '', '未提及；片中：折扣後1000元港幣', '折扣後1000元港幣', '54:00', '折扣後1000元港幣', 'D17_new28', '', '是'),
 ('V135', 'COACH', 'Coach店折扣', '購物', '', '未提及；片中招牌店內全品割引後再減25%（畫面截斷）', '只係經過睇', '56:00', '店内全品 割引後から', 'D17_new29', '', '否'),
 ('V135', 'Lindt', 'Lindt朱古力Outlet', '購物', '', '未提及；片中無價錢', '第一次見Lindt都有Outlet', '57:20', '第一次見Lindt都有Outlet', 'D17_new30', '', '否'),
 ('V135', 'スポーツ用品店エリア', '運動用品店區', '購物', '', '未提及；片中無價錢', '比較多運動用品店的', '58:00', '比較多運動用品店的', 'D17_new31', '', '否'),
 ('V135', 'コインロッカー', '投幣儲物櫃', '服務', '', '未提及；片中無價錢', 'ByeBye出發', '53:00', 'ByeBye 出發！', 'D17_new32', '', '是'),
 ('V136', '光のトンネル', '光之隧道', '景點', '', '門票包含', '慢慢走，細心欣賞', '66:00', '慢慢走，細心欣賞', 'D17_new33', '', '是'),
 ('V136', 'イルミネーション ピラミッド', '燈飾金字塔', '景點', '', '門票包含', '現場觀看會再震撼很多倍', '66:40', '現場觀看會再震撼很多倍', 'D17_new34', '', '是'),
 ('V136', '光の河', '光之河', '景點', '', '門票包含；片中字幕：水上燈飾規模約120公尺，每輪約10分鐘', '大家一起靜心欣賞這裡的燈展', '64:40', '大家一起靜心欣賞這裡的燈展', 'D17_new35', '', '是'),
 ('V136', 'クリスマスツリー イルミネーション', '聖誕樹燈飾', '景點', '', '門票包含', '燈飾隨著音樂節奏閃爍；興奮得莫名奇妙', '62:20', '燈飾隨著音樂節奏閃爍', 'D17_new36', '', '是'),
 ('V137', '幻の手羽先', '夢幻手羽先', '主菜', '', '未提及；片中無價錢；外部參考HotPepper幻の手羽先5本¥660（2026-11-18更新，2026-12-15查）', '重手的胡椒味，尖椒', '70:40', '重手的胡椒味', 'D17_new37', '', '是'),
 ('V137', 'きゅうり竹輪', '青瓜竹輪', '小食', 390, '片中字幕390円', '他們還有很多特色小吃', '70:20', '竹輪黃瓜 390円', 'D17_new38', '', '是'),
 ('V137', '居酒屋 実食', '居酒屋實食', '主菜', '', '未提及；片中無總價', '很有氣氛的居酒屋', '71:20', '很有氣氛的居酒屋', 'D17_new39', '', '是'),
 ('V138', 'モーニングメニュー', '早餐餐牌（咖啡¥600起）', '主菜', 600, '片中餐牌ブレンドコーヒーHOT/ICE¥600、カフェ・オ・レ¥650', '不過都有齊咖啡、奶茶、果汁和朱古力', '73:20', '不過都有齊咖啡、奶茶、果汁和朱古力', 'D17_new40', '', '是'),
 ('V138', 'シャンティールージュスペシャル', '紅豆忌廉四色果醬多士', '主菜', '', '未提及；片中餐牌飲品＋¥400（早餐時段）', '四種果醬果香十足，等了不夠十分鐘就到我們了', '74:00', '四種果醬果香十足', 'D17_new41', '', '是'),
 ('V139', '青春の丘 エレベーター塔', '青春之丘電梯塔', '景點', '', '門票包含', '參照天空之城、哈爾移動城堡打造的電梯塔', '76:20', '參照天空之城、哈爾移動城堡打造的電梯塔', 'D17_new42', '', '是'),
 ('V139', 'ジブリの大倉庫 展示', '吉卜力大倉庫展示', '景點', '', '門票包含', '在吉卜力的世界放下所有煩惱', '77:40', '在吉卜力的世界放下所有煩惱', 'D17_new43', '', '是'),
 ('V139', 'オリヲン座', '大倉庫戲院', '體驗', '', '門票包含', '會播放一套短片', '80:40', '會播放一套', 'D17_new44', '', '是'),
 ('V139', 'シベリあん', '大倉庫小食店（蜂蜜西伯利亞蛋糕）', '小食', '', '未提及；片中無價錢', '幸好大倉庫也有食物可以購買，點了一包麥茶', '79:00', '蜂蜜西伯利亞蛋糕', 'D17_new45', '', '是'),
 ('V139', 'もののけの里', '幽靈公主之里', '景點', '', '門票包含', '暫時是最新的', '83:20', '暫時是最新的', 'D17_new46', '', '是'),
 ('V140', '店内エプロン', '店內圍裙', '服務', '', '未提及', '店內有圍裙提供，以防醬汁濺髒衣物', '85:30', '店內有圍裙提供，以防醬汁濺髒衣物', 'D17_new47', '', '是'),
 ('V140', '海老つけ麺', '蝦沾麵', '主菜', 1030, '片中餐牌海老つけ麺¥1,030', '主打是超濃厚豚骨湯底（主持講法，實際為蝦湯）', '85:40', '主打是超濃厚既豚骨湯底', 'D17_new48', '', '是'),
 ('V141', '蟹寿司', '蟹壽司', '主菜', '', '未提及；片中無價錢', '本身的蟹腳鮮甜就不在話下，口感非常豐富', '89:00', '本身的蟹腳鮮甜就不在話下', 'D17_new49', '', '是'),
 ('V141', '浜焼き（貝・蟹）', '浜燒貝類／蟹', '主菜', '', '未提及；片中無價錢', '有時候會有點膩', '88:40', '有時候會有點膩', 'D17_new50', '', '是'),
 ('V142', '本殿', '本殿', '景點', 0, '免費', '這個洗手舍的飛龍雕刻好美啊（手水舍）', '91:00', '這個洗手舍的飛龍雕刻好美啊', 'D17_new51', '', '是'),
 ('V142', 'たこ神 たこ焼き', '章魚燒車（たこ神）', '小食', '', '未提及；片中無價錢，流動車位置可能變', '粉漿雖然是半熟，裡面還有紫薑', '91:30', '裡面還有紫薑', 'D17_new7', '', '是'),
 ('V143', '名古屋コーチン親子丼', '名古屋交趾雞親子丼', '主菜', '', '未提及；片中無價錢；外部參考サカエチカ店名古屋コーチン親子丼¥1,560（Uber Eats，2026-12-15查）', '加七味粉便會有另一種味道了；原味炸雞', '94:40', '便會有另一種味道了', 'D17_new52', '', '是'),
 ('V144', 'ミルクレープ', '千層水果蛋糕（招牌）', '甜品', '', '未提及；片中字幕招牌，價錢畫面截斷；草莓蛋糕片中¥1,000', '難怪得一天最早賣完也是它（草莓蛋糕）', '97:00', '草莓蛋糕 1000円', 'D17_new53', '', '是'),
 ('V144', '紅茶・コーヒー', '花茶／咖啡', '飲品', 900, '片中餐牌花茶多為¥900、Fresh Fruit Tea¥1,300', '其實蛋糕配花茶是最合襯的；他們的咖啡中規中矩', '96:40', '不過其實蛋糕配花茶是最合襯的', 'D17_new54', '', '是'),
 ('V145', 'ミルクレープ', '千層水果蛋糕（招牌）', '甜品', '', '未提及；V144片中字幕招牌，價錢畫面截斷；草莓蛋糕片中¥1,000', '後備分店：同V144榮本店招牌，呢間未親身試', '非影片・2026-12-15', 'V144片中（97:00）：草莓蛋糕 1000円', 'D17_new53', '後備分店：當日蛋糕款同存貨未核實。', '否'),
 ('V145', '紅茶・コーヒー', '花茶／咖啡', '飲品', 900, 'V144片中餐牌花茶多為¥900、Fresh Fruit Tea¥1,300', '後備分店：同V144榮本店，呢間未親身試', '非影片・2026-12-15', 'V144片中（96:40）：不過其實蛋糕配花茶是最合襯的', 'D17_new54', '後備分店：餐牌以店內為準。', '否'),
 ('V146', 'ミルクレープ', '千層水果蛋糕（招牌）', '甜品', '', '未提及；V144片中字幕招牌，價錢畫面截斷；草莓蛋糕片中¥1,000', '後備分店：同V144榮本店招牌，呢間未親身試', '非影片・2026-12-15', 'V144片中（97:00）：草莓蛋糕 1000円', 'D17_new53', '後備分店：當日蛋糕款同存貨未核實。', '否'),
 ('V146', '紅茶・コーヒー', '花茶／咖啡', '飲品', 900, 'V144片中餐牌花茶多為¥900、Fresh Fruit Tea¥1,300', '後備分店：同V144榮本店，呢間未親身試', '非影片・2026-12-15', 'V144片中（96:40）：不過其實蛋糕配花茶是最合襯的', 'D17_new54', '後備分店：餐牌以店內為準。', '否'),
 ('V147', 'ミルクレープ', '千層水果蛋糕（招牌）', '甜品', '', '未提及；V144片中字幕招牌，價錢畫面截斷；草莓蛋糕片中¥1,000', '後備分店：同V144榮本店招牌，呢間未親身試', '非影片・2026-12-15', 'V144片中（97:00）：草莓蛋糕 1000円', 'D17_new53', '後備分店：當日蛋糕款同存貨未核實。', '否'),
 ('V147', '紅茶・コーヒー', '花茶／咖啡', '飲品', 900, 'V144片中餐牌花茶多為¥900、Fresh Fruit Tea¥1,300', '後備分店：同V144榮本店，呢間未親身試', '非影片・2026-12-15', 'V144片中（96:40）：不過其實蛋糕配花茶是最合襯的', 'D17_new54', '後備分店：餐牌以店內為準。', '否'),
 ('V148', 'ミルクレープ', '千層水果蛋糕（招牌）', '甜品', '', '未提及；V144片中字幕招牌，價錢畫面截斷；草莓蛋糕片中¥1,000', '後備分店：同V144榮本店招牌，呢間未親身試', '非影片・2026-12-15', 'V144片中（97:00）：草莓蛋糕 1000円', 'D17_new53', '後備分店：當日蛋糕款同存貨未核實。', '否'),
 ('V148', '紅茶・コーヒー', '花茶／咖啡', '飲品', 900, 'V144片中餐牌花茶多為¥900、Fresh Fruit Tea¥1,300', '後備分店：同V144榮本店，呢間未親身試', '非影片・2026-12-15', 'V144片中（96:40）：不過其實蛋糕配花茶是最合襯的', 'D17_new54', '後備分店：餐牌以店內為準。', '否'),
 ('V149', 'ミルクレープ', '千層水果蛋糕（招牌）', '甜品', '', '未提及；V144片中字幕招牌，價錢畫面截斷；草莓蛋糕片中¥1,000', '後備分店：同V144榮本店招牌，呢間未親身試', '非影片・2026-12-15', 'V144片中（97:00）：草莓蛋糕 1000円', 'D17_new53', '後備分店：當日蛋糕款同存貨未核實。', '否'),
 ('V149', '紅茶・コーヒー', '花茶／咖啡', '飲品', 900, 'V144片中餐牌花茶多為¥900、Fresh Fruit Tea¥1,300', '後備分店：同V144榮本店，呢間未親身試', '非影片・2026-12-15', 'V144片中（96:40）：不過其實蛋糕配花茶是最合襯的', 'D17_new54', '後備分店：餐牌以店內為準。', '否'),
 ('V150', 'ミルクレープ', '千層水果蛋糕（招牌）', '甜品', '', '未提及；V144片中字幕招牌，價錢畫面截斷；草莓蛋糕片中¥1,000', '後備分店：同V144榮本店招牌，呢間未親身試', '非影片・2026-12-15', 'V144片中（97:00）：草莓蛋糕 1000円', 'D17_new53', '後備分店：當日蛋糕款同存貨未核實。只外帶。', '否'),
 ('V150', '紅茶・コーヒー', '花茶／咖啡', '飲品', 900, 'V144片中餐牌花茶多為¥900、Fresh Fruit Tea¥1,300', '後備分店：同V144榮本店，呢間未親身試', '非影片・2026-12-15', 'V144片中（96:40）：不過其實蛋糕配花茶是最合襯的', 'D17_new54', '⚠️只外帶店，堂食飲品未必供應，以店內為準。', '否'),
 ('V151', '小倉あんプレスサンド', '小倉紅豆熱壓吐司', '菜式', '', '未提及；飲品價包一份（片中飲品¥450起）；外部2026資料飲品約¥520起', '小倉紅豆微甜不膩，吐司厚但鬆軟，成個好好食；主持話嚟呢間點小倉紅豆就夠', '01:12–01:44', '我這次是為了小倉紅豆而來的', 'D18_new0', '', '是'),
 ('V151', '野菜玉子プレスサンド', '玉子蔬菜熱壓吐司', '菜式', '', '未提及；飲品價包一份', '玉子俾得好滿、外皮酥脆，但入面蛋偏乾；唔及小倉紅豆', '01:44–02:07', '只是裡面的蛋吃起來偏乾', 'D18_new2', '', '是'),
 ('V152', '姫龜神社・恋愛みくじ／絵馬', '姬龜神社戀愛籤／愛心繪馬', '體驗', '', '未提及', '到處擺滿愛心戀愛籤，好可愛，很多人慕名寫愛心繪馬', '03:55–04:12', '求姻緣的姫龜神社是這裡最有名的', 'D18_new5', '', '否'),
 ('V152', '開運みくじ', '開運籤（扇／招財貓）', '體驗', '', '未提及', '兩人各抽一個：扇子（厄運退散）、招財貓，主持抽中最想要嘅招財貓好開心', '04:12–04:38', '我抽到的是招財貓', 'D18_new6', '', '是'),
 ('V152', 'おもかる石', '輕重石許願', '體驗', '', '未提及', '點舉都覺得好重，笑言心願太難達成', '04:38–04:59', '如果覺得比想像中輕，心願就會成真', 'D18_new7', '', '是'),
 ('V153', '名鉄 犬山城下町きっぷ', '名鐵犬山城下町套票', '交通票券', 1380, '片中2023年價¥1,380；2026現行名鐵名古屋出發成人¥1,950（CentX app版¥1,840），包名鐵往返（至犬山遊園站）、犬山城入場券、有樂苑折扣券（¥1,500→¥1,100）、城下町優惠券；發售至2027-02-28，12月29–31日及2027-01-26不可用（名鐵官方2026-12查）', '買好用乘車券入閘，犬山列車喺名鐵名古屋站1號月台', '02:18–03:09', '犬山城的套票一個人是1380日元', 'D18_new3', '', '是'),
 ('V153', '天守閣展望台', '天守展望台', '亮點', 1000, '門票包入場；套票包門票', '主持趕行程冇上去；城旁有名產店同御守販賣區', '05:23–05:44', '犬山城最上面是有景觀台', 'D18_new8', '', '否'),
 ('V154', '串物の町犬山（32種）', '串物町犬山活動32種串物', '活動', '', '未提及；逐串買', '慕名而來爆食串物，食到第10串飽到不行；城下町懷舊舒服，邊行邊食好正', '05:46–06:05', '總共有32種看起來很厲害的串物', 'V18_new3', '', '是'),
 ('V155', '抹茶バーム串', '抹茶年輪蛋糕串', '菜式', '', '未提及', '年輪蛋糕濕潤，抹茶偏甜冇苦味，整體清爽唔錯；可內用有免費茶，適合休息', '06:05–06:29', '抹茶比較偏甜一點，沒有什麼苦味', 'D18_new10', '', '是'),
 ('V156', 'だし巻き玉子串', '玉子燒串（柴魚湯杯）', '菜式', '', '未提及', '甜口玉子燒帶柴魚味，鍾意玉子燒嘅人應該會好愛', '06:29–06:48', '甜口玉子燒帶有柴魚的味道', 'D18_new11', '', '是'),
 ('V157', 'たこの唐揚げ串', '炸章魚串', '菜式', '', '未提及', '睇落乾但食落juicy，有啲似鹹酥雞魷魚；覺得還好，可吃可不吃', '06:48–07:09', '這個我覺得還好啦，可吃可不吃', 'D18_new12', '', '是'),
 ('V158', '牛タン串', '烤牛舌串', '菜式', 550, '片中明言¥550，係當日最貴一串', '大大驚艷：四片有厚度唔係薄切，調味剛好；這一串一定要吃', '07:09–07:40', '這一串一定要吃一下', 'D18_new14', '', '是'),
 ('V159', '醤油おこげ串', '醬油鍋巴烤飯糰串（愛心形）', '菜式', '', '未提及；外部參考¥250（2026-06）', '外皮酥脆似鍋巴唔黏牙，口味唔錯；配漬物要配飯食，單食太鹹；OK可以試', '07:40–08:07', '外皮是酥脆的很像是鍋巴', 'D18_new15', '', '是'),
 ('V160', '華串カツ（五色あられ）', '五色冰雹豬肉串炸', '菜式', '', '未提及', '中看不中吃：外層小米果冇味，豬五花偏油膩', '08:07–08:33', '單純的中看不中吃的一串', 'D18_new17', '', '是'),
 ('V160', '大根の煮物串', '滷蘿蔔串', '菜式', '', '未提及', '滷得好透但超級重口味超鹹，要塞高麗菜', '08:33–08:52', '連我都覺得超鹹', 'D18_new18', '', '是'),
 ('V161', '飛騨牛すき焼き串', '飛驒牛串（配仙貝）', '菜式', '', '未提及', '肉嫩但唔及高山嘅飛驒牛（應該唔係A5）；醬汁留喺仙貝上面一齊食幾正', '08:52–09:21', '完全不能跟高山的比', 'D18_new19', '', '是'),
 ('V162', 'りんご飴', '整顆蘋果糖葫蘆', '菜式', '', '未提及；外部參考プレーン¥600（2024）；可加¥100切件', '蘋果好甜加糖衣更甜；主持本身唔愛糖葫蘆，同行者好鍾意，鍾意糖葫蘆可試', '09:21–09:51', '用一整顆蘋果做的糖葫蘆', 'D18_new21', '', '是'),
 ('V163', '柴犬串', '柴犬年糕串', '菜式', '', '未提及', '可愛到唔捨得咬；口感似年糕配糰子醬，要沾鹹甜醬油先有味；可以為可愛食一下', '09:51–10:16', '可以為了可愛吃一下的那種', 'D18_new22', '', '是'),
 ('V164', 'こんにゃく串', '蒟蒻串', '菜式', '', '未提及', '以為係糰子原來係蒟蒻，鹹醬配蒟蒻超好食唔鹹好清爽，這一串要來吃', '10:16–10:43', '搭配上蒟蒻超好吃的，這一串要來吃', 'D18_new23', '', '是'),
 ('V165', 'うな重 小花（1/2尾）', '鰻魚蓋飯小花（半條）', '菜式', 2288, '片中餐牌2023年價：小花¥2,288、花¥3,157、上¥4,158、特上¥5,797（現價可能已調整）', '最小份量鰻魚都唔少；外層微焦酥脆、肉質細緻軟嫩冇土味，白飯淋醬汁超好食', '11:32–11:57', '外層用獨門醬汁烤炙，烤的微焦帶有酥酥的口感', 'D18_new26', '', '是'),
 ('V165', 'ひつまぶし五膳', '鰻魚飯五吃（花岡五膳）', '菜式', '', '未提及；片中未讀出五吃價錢；餐牌ひつまぶし半條¥2,618起（2023年）', '五吃：原味→加配料→茶泡飯→梅子紫蘇茶泡飯（花岡獨有）→自選；整體好正，一定要來吃', '11:57–13:14', '這一家真的一定要來吃吃看，真的很厲害', 'D18_new27', '', '是'),
 ('V165', '梅茶漬け（四膳目）', '梅子紫蘇茶泡飯（第四吃）', '菜式', '', '未提及；五膳其中一吃', '據說梅子助消化解膩，但主持覺得冇乜梅子味；茶泡飯飯變濕，主持較唔鍾意嗰種食法', '12:48–13:02', '我自己覺得沒有什麼梅子味了', 'D18_new28', '', '是'),
 ('V166', '入場券', '展望台入場券', '門票', 1000, '片中2023年¥1,000；2026現行大人平日¥1,000、週末假日¥1,200', '42樓售票機買票，長扶梯上46樓', '13:44–14:02', '每個人是1000日元', 'D18_new29', '', '是'),
 ('V166', '夜景・45F吧台區', '百萬夜景＋45樓吧台座位', '亮點', '', '未提及；包入場', '半露天兩層迴廊一覽無遺，真的很漂亮；唔趕時間可坐吧台區放鬆', '14:02–14:33', '真的是可以看到一覽無遺的景色，真的很漂亮', 'D18_new30', '', '是'),
 ('V167', '地下鉄全線24時間券', '地下鐵全線24小時券', '交通票券', 760, '大人¥760／小童¥380（2026-12-15交通局官方核實）', '清單式提及，主持無實食／實玩評價', '02:12', '最好就是買一張名古屋地鐵一日券760日圓左右，讓你可以24小時內無限次乘搭地鐵', 'V19_new0', '首次入閘起24小時，跨兩日可用。', '否'),
 ('V167', 'バス・地下鉄全線一日乗車券', '巴士・地下鐵全線一日券', '交通票券', 870, '大人¥870／小童¥430（官方核實；片中未提及）', '清單式提及，主持無實食／實玩評價', '02:12', '（片中只提¥760券，此為官方核實補充）', 'V19_new0', '始發至終發，市巴士+地下鐵全線。', '否'),
 ('V167', 'ドニチエコきっぷ', 'Donichi Eco週末假日券', '交通票券', 620, '大人¥620／小童¥310（官方核實；片中未提及）', '清單式提及，主持無實食／實玩評價', '02:12', '（片中未提及，官方核實補充）', 'V19_new0', '只限週六日・假日・每月8日。2026-12-26・27適用，最平。', '否'),
 ('V168', '早朝の市場', '清晨批發市場', '亮點', '', '未提及；入場免費', '清單式提及，主持無實食／實玩評價', '04:44', '再走五分鐘就是全日本最大的中央市場柳橋中央市場', 'V19_new1', '物販早朝至10:00頃，8–10點一般客較好行。', '否'),
 ('V168', '市場グルメ', '市場美食店', '美食', '', '未提及；各店不同', '清單式提及，主持無實食／實玩評價', '04:44', '（主持只提市場名，無介紹個別店）', 'V19_new1', 'V016地魚食堂喺市場內；飲食店營業時間各異。', '否'),
 ('V169', '一般シート', '一般席', '門票', 1600, '大人¥1,600起／小童¥1,000起（網上價，2026-12-15核實）', '清單式提及，主持無實食／實玩評價', '04:53', '這裡是有你躺著也可以享受日本星空的柯尼卡美能達天文館', 'V19_new2', 'LED圓頂，娛樂性作品為主。', '否'),
 ('V169', 'オーロラシート／イルミネーションウェルカムドーム', '極光席／聖誕燈飾圓頂', '體驗', 4200, '極光席¥4,200起／席（2人）', '清單式提及，主持無實食／實玩評價', '04:53', '（片中未提及，網上核實補充）', 'V19_new2', 'Illumination Welcome Dome 2026-11-12至12-25，啱聖誕。', '否'),
 ('V170', '名古屋市科学館プラネタリウム', '名古屋市科學館天象儀', '門票', 1000, '展示+天象儀大人¥1,000；展示のみ¥500（2026-10-01改價）', '清單式提及，主持無實食／實玩評價', '05:04', '擁有全球最大天像儀的名古屋市科學館', 'D19_extra_art', '12月每日6場，座席要預約留意。', '否'),
 ('V170', '名古屋市美術館', '名古屋市美術館常設展', '門票', 450, '大人¥450；科學館共通券¥750（不包天象儀）', '清單式提及，主持無實食／實玩評價', '05:06', '名古屋市美術館', 'D19_extra_art', '週五開至20:00。', '否'),
 ('V170', '白川公園散策', '白川公園散步', '亮點', '', '未提及；免費', '清單式提及，主持無實食／實玩評價', '04:58', '適合休閒散步的白川公園', 'V19_new3', '伏見酒店附近，雕塑同綠地。', '否'),
 ('V171', '東山動植物園入園', '東山動植物園入園', '門票', 800, '大人¥800（2026-10-01改價）；中學生以下免費', '清單式提及，主持無實食／實玩評價', '05:26', '除了有東山動植物園有450種動物睇之外', 'V19_new4', '9:00–16:50，入園至16:30。', '否'),
 ('V171', '桜の回廊', '櫻花迴廊', '亮點', '', '未提及；包入園料', '清單式提及，主持無實食／實玩評價', '05:31', '它旁邊的植物園還有一個有1000棵櫻花的櫻花迴廊', 'D19_extra_skytower', '12月無櫻花，植物園照行。', '否'),
 ('V171', '東山スカイタワー', '東山天空塔夜景', '門票', 300, '大人¥300；動植物園共通券¥880', '清單式提及，主持無實食／實玩評價', '05:36', '被選為日本夜景100選的東山天空塔', 'D19_extra_skytower', '開至21:30，夜景時段去得。', '否'),
 ('V172', '馬喰ランチ', '馬喰午市套餐', '菜式', 3000, '午市約¥3,000；榮限定Premium午市¥3,500（未稅，網上核實）', '清單式提及，主持無實食／實玩評價', '06:36', '和我介紹過的飛驒牛專門店馬喰一代', 'V19_new5', '主持無實食呢間分店；價錢網上核實。', '否'),
 ('V172', '最とび炭火焼コース', '最飛驒牛炭火燒晚市套餐', '菜式', 13200, '¥13,200（超HK$500門檻，留意）', '清單式提及，主持無實食／實玩評價', '06:36', '（片中未提價，網上核實補充）', 'V19_new5', '晚市高級套餐超人均門檻，午市先抵。', '否'),
 ('V173', '徳川園入園', '德川園入園', '門票', 300, '大人¥300；中學生以下免費', '清單式提及，主持無實食／實玩評價', '06:51', '大曾根站就有呈現出江戶時代主要大名庭園的德川園', 'V19_new6', '9:30–17:30；12-28起休。', '否'),
 ('V173', '徳川美術館', '德川美術館（聖誕期間休館）', '門票', 2000, '大人¥1,600–2,000（視展覽）', '清單式提及，主持無實食／實玩評價', '06:56', '和以收藏德川家康遺物聞名的德川美術館', 'D19_extra_tokugawa_museum', '⚠️2026-12-14至2027-01-04休館，行程期間去唔到。', '否'),
 ('V174', '入館料', '水族館入館', '門票', 2030, '大人¥2,030；持一日券出示¥1,830', '清單式提及，主持無實食／實玩評價', '08:04', '還有我上集介紹過的超大型名古屋港水族館', 'V19_new7', '冬季9:30–17:00；12-22至1-11每日開。', '否'),
 ('V174', 'シャチ・イルカパフォーマンス', '虎鯨・海豚表演', '亮點', '', '未提及；包入館料', '清單式提及，主持無實食／實玩評價', '08:06', '全部都是非常適合一家大小來玩的地方', 'V19_new7', '表演時間出發前查官方。', '否'),
 ('V174', '名古屋港ポートビル・南極観測船ふじ', '港口塔・海洋博物館・富士號', '周邊設施', '', '未提及；4設施共通券大人¥2,440', '清單式提及，主持無實食／實玩評價', '07:55', '那裡有名古屋港口塔展望室、名古屋海洋博物館、南極觀測船富士號', 'D19_extra_port', '2026-12-01重開（8-11月休館）。', '否'),
 ('V175', '入館料', '鐵道館入館', '門票', 1200, '大人¥1,200；小中高生¥500', '清單式提及，主持無實食／實玩評價', '09:45', '磁浮列車與鐵道館', 'V19_new8', '10:00–17:30；12-28起休。', '否'),
 ('V175', '鉄道ジオラマ・シミュレータ', '鐵道模型・模擬駕駛', '體驗', '', '未提及；部分設施另收費', '清單式提及，主持無實食／實玩評價', '09:45', '（主持只提館名）', 'V19_new8', '模擬器先到先得另收費。', '否'),
 ('V176', '巨大クリスマスツリー（生モミの木）', '巨型聖誕樹（真冷杉木）', '景點', '', '免費觀覽（入場無料）', '無旁白，航拍實況', '00:10', '（無旁白，畫面證據）', 'D21_new0', 'エディオン久屋広場主樹，首日夜晚亮燈實拍。', '否'),
 ('V176', '屋台・飲食ブース（17店舗）', '攤檔區（共17間，飲食12間）', '攤檔', '', '未提及（片中無餐牌近鏡，官方無價格一覽）', '無旁白，航拍實況', '00:30', '（無旁白，畫面證據）', 'D21_new1', '紅白帳篷飲食區＋攤檔排；德國鄉土料理、熱紅酒、歐洲雜貨為主（外部資料）。首日夜晚人流唔算擠迫。', '否'),
 ('V176', 'メリーゴーラウンド＋ふわふわサンタ', '旋轉木馬（今年復活）＋巨型充氣聖誕老人', '遊具', '', '未提及（遊具另計）', '無旁白，航拍實況', '01:26', '（無旁白，畫面證據）', 'D21_new2', 'エンゼル広場一帶：旋轉木馬、巨型充氣聖誕老人、小聖誕樹同影相燈飾拱門。', '否'),
 ('V176', 'エンゼル広場会場', 'Angel廣場第二會場', '會場', '', '免費入場', '無旁白，航拍實況', '00:58', '（無旁白，畫面證據）', 'D21_new3', '第二會場5店舗，有限定店、機動遊戲同影相位；兩個廣場一齊行先完整。', '否'),
]

FRAME_MAP = {
 "V001_venue":100,"V001_toast":295,"V001_icecream":242,"V001_coffee":268,
 "V002_venue":350,"V002_oden":368,"V002_kushikatsu":440,"V002_beeftendon":472,
 "V003_venue":525,"V003_souv1":565,"V003_souv2":600,"V003_cashew":608,"V003_souv3":630,
 "V004_venue":745,"V004_tebasaki":785,"V004_chicken2":878,"V004_kishimen2":912,
 "V005_venue":995,"V005_croquette":1025,"V005_tonkatsu":1080,
 "V006_venue":1165,"V006_hitsumabushi":1215,"V006_liver2":1315,"V006_unagi2":1335,"V006_sake":1370,
 "V007_venue":1445,"V007_sake":1475,"V007_highball2":1545,"V007_trotter2":1568,"V007_ostrich2":1612,
 "V008_sign":1708,"V008_ramen":1765,"V008_pork":1795,
 "V009_venue":1855,"V009_parfait":1905,"V009_burrata":1935,
 # --- video 2 (IZIaltcpvUw, frames in video2/frames2/) ---
 "V010_venue":80,"V010_tamago":137,"V010_hitsumabushi":155,
 "V011_venue":245,"V011_pudding":283,"V011_milkpudding":343,
 "V012_venue":380,"V012_toast2":445,
 "V013_venue":465,"V013_misokatsu":490,
 "V014_venue":535,"V014_eeldon2":582,"V014_liversoup":570,
 "V015_venue":630,"V015_skin":653,"V015_thigh":662,"V015_karaage":674,"V015_wings":690,
 "V016_venue2":745,"V016_seafooddon":753,"V016_otoro":760,
 "V017_venue":805,"V017_misokatsu":825,
 "V018_venue2":905,"V018_udon2":915,
 # --- video 3 (c5BG1kABIXU, frames in video3-c5BG1kABIXU/frames/) ---
 "V_new0":23,"V_new1":178,"V_new2":455,"V_new3":530,"V_new4":668,
 "D_new0":40,"D_new1":60,"D_new2":83,"D_new3":243,"D_new4":284,"D_new5":355,
 "D_new6":522,"D_new7":561,"D_new8":593,"D_new9":387,"D_new10":713,"D_new11":757,
 "D_new12":816,"D_new13":834,"D_new14":934,"D_new15":957,"D_new16":961,"D_new17":980,
 # --- video 4 (_41VYoJwoGE, frames in video4-_41VYoJwoGE/frames4/) ---
 "V4_new0":11,"V4_new1":88,"V4_new2":149,"V4_new3":206,"V4_new4":364,"V4_new5":664,"V4_new6":751,"V4_new7":783,
 "D4_new0":38,"D4_new1":65,"D4_new2":99,"D4_new3":190,"D4_new4":200,"D4_new5":290,"D4_new6":310,"D4_new7":385,"D4_new8":430,"D4_new9":603,"D4_new10":610,"D4_new11":722,"D4_new12":729,"D4_new13":741,"D4_new14":679,"D4_new15":759,"D4_new16":843,"D4_new17":910,"D4_new18":970,"D4_new19":1036,"D4_new20":1188,
 # --- video 5 (lBW2-g8X1Tw, frames in video5-lBW2-g8X1Tw/frames/) ---
 "V5_new0":730,"V5_new1":794,
 "D5_new0":742,"D5_new1":745,"D5_new2":767,"D5_new3":786,"D5_new4":818,"D5_new5":818,"D5_new6":818,"D5_new7":818,"D5_new8":818,"D5_new9":818,"D5_new10":810,
 # --- video 6 (Mi8o6COkGAU, frames in video6-Mi8o6COkGAU/frames/) ---
 "V6_new0":75,
 "V6_new1":150,
 "V6_new2":260,
 "V6_new3":340,
 "V6_new4":440,
 "V6_new5":560,
 "V6_new6":600,
 "V6_new7":690,
 "V6_new8":810,
 "V6_new9":860,
 "V6_new10":960,
 "V6_new11":1070,
 "V6_new12":1110,
 "V6_new13":1180,
 "V6_new14":1230,
 "V6_new15":1320,
 "V6_new16":1410,
 "V6_new17":1520,
 "V6_new18":1590,
 "V6_new19":1660,
 "V6_new20":1780,
 "V6_new21":1910,
 "V6_new22":1940,
 "V6_new23":1980,
 "V6_new24":2030,
 "V6_new25":2070,
 "D6_new0":230,
 "D6_new1":240,
 "D6_new2":450,
 "D6_new3":1140,
 "D6_new4":1150,
 "D6_new5":1190,
 "D6_new6":1350,
 "D6_new7":1600,
 "D6_new8":1990,
 "D6_new9":2050,
 "D6_new10":1910,
 "D6_new11":930,
 "D6_new12":645,
 "D6_new13":870,
 "D6_new14":350,
 # --- video 7 (GDO78xs1nTE, frames in video7-GDO78xs1nTE/frames/) ---
 "D7_new0":99,
 "D7_new1":126,
 "D7_new2":113,
 "D7_new3":138,
 "D7_new4":133,
 "D7_new5":211,
 "D7_new6":317,
 "D7_new7":229,
 "D7_new8":258,
 "D7_new9":365,
 "D7_new10":406,
 "D7_new11":415,
 "D7_new12":460,
 "D7_new13":465,
 "D7_new14":606,
 "D7_new15":588,
 "D7_new16":615,
 "D7_new17":1132,
 "D7_new18":1155,
 "D7_new19":1175,
 "D7_new20":1180,
 "D7_new21":1260,
 "D7_new22":1265,
 "D7_new23":1282,
 "D7_new24":1311,
 "D7_new25":1341,
 "D7_new26":1316,
 "V7_new0":60,
 "V7_new1":120,
 "V7_new2":144,
 "V7_new3":379,
 "V7_new4":439,
 "V7_new5":468,
 "V7_new6":1087,
 "V7_new7":1230,
 "V7_new8":1291,
 # --- video 8 (gC8cN8Weqzk, frames in video8-gC8cN8Weqzk/frames/) ---
 "D8_new0":104,
 "D8_new2":267,
 "D8_new3":241,
 "D8_new4":354,
 "D8_new5":430,
 "D8_new6":480,
 "D8_new7":508,
 "D8_new8":569,
 "D8_new9":656,
 "D8_new10":761,
 "D8_new11":861,
 "D8_new12":1057,
 "D8_new13":1073,
 "D8_new14":1122,
 "D8_new15":1246,
 "D8_new16":1267,
 "D8_new17":1311,
 "D8_new18":1370,
 "D8_new19":1440,
 "D8_new20":1451,
 "D8_new21":1489,
 "D8_new22":1515,
 "V8_new0":93,
 "V8_new1":161,
 "V8_new2":300,
 "V8_new3":368,
 "V8_new4":625,
 "V8_new5":704,
 "V8_new6":813,
 "V8_new7":1000,
 "V8_new8":1127,
 "V8_new9":1307,
 "V8_new10":1414,
 "V8_new11":1467,
 "V9_new0":25,
 "D9_new0":43,
 "D9_new1":75,
 "V9_new1":87,
 "D9_new2":133,
 "D9_new3":149,
 "D9_new4":175,
 "D9_new5":201,
 "D9_new6":223,
 "D9_new7":259,
 "D9_new8":303,
 "D9_new9":340,
 "D9_new10":370,
 "D9_new11":414,
 "V10_new0":55,
 "V10_new1":57,
 "V10_new2":60,
 "V10_new3":76,
 "V10_new4":83,
 "V10_new5":118,
 "V10_new6":121,
 "V10_new7":129,
 "V10_new8":133,
 "V10_new9":146,
 "V10_new10":180,
 "V10_new11":211,
 "V10_new12":218,
 "V10_new13":225,
 "V10_new14":244,
 "V10_new15":260,
 "V10_new16":306,
 "V10_new17":332,
 "D10_new0":58,
 "D10_new1":66,
 "D10_new2":59,
 "D10_new3":68,
 "D10_new4":70,
 "D10_new5":72,
 "D10_new6":71,
 "D10_new7":74,
 "D10_new8":76,
 "D10_new9":82,
 "D10_new10":80,
 "D10_new11":96,
 "D10_new12":105,
 "D10_new13":107,
 "D10_new14":109,
 "D10_new15":120,
 "D10_new16":124,
 "D10_new17":344,
 "D10_new18":131,
 "D10_new19":141,
 "D10_new20":135,
 "D10_new21":168,
 "D10_new22":170,
 "D10_new23":172,
 "D10_new24":173,
 "D10_new25":175,
 "D10_new26":183,
 "D10_new27":186,
 "D10_new28":192,
 "D10_new29":215,
 "D10_new30":216,
 "D10_new31":220,
 "D10_new32":222,
 "D10_new33":223,
 "D10_new34":224,
 "D10_new35":229,
 "D10_new36":230,
 "D10_new37":231,
 "D10_new38":234,
 "D10_new39":250,
 "D10_new40":254,
 "D10_new41":256,
 "D10_new42":270,
 "D10_new43":282,
 "D10_new44":292,
 "D10_new45":296,
 "D10_new46":315,
 "D10_new47":321,
 "D10_new48":338,
 "D10_new49":334,
 "V11_new0":0,
 "V11_new1":0,
 "V11_new2":0,
 "V11_new3":0,
 "V11_new4":0,
 "V11_new5":0,
 "V11_new6":0,
 "V11_new7":0,
 "V11_new8":0,
 "V11_new9":0,
 "D11_new0":3,
 "D11_new1":3,
 "D11_new2":3,
 "D11_new3":3,
 "D11_new4":3,
 "D11_new5":3,
 "D11_new6":3,
 "D11_new7":3,
 "D11_new8":3,
 "D11_new9":3,
 "D11_new10":3,
 "D11_new11":3,
 "D11_new12":3,
 "D11_new13":3,
 "D11_new14":3,
 "D11_new15":3,
 "D11_new16":3,
 "D11_new17":3,
 "D11_new18":3,
 "D11_new19":3,
 "V12_new0":0,
 "D12_new0":20,
 "D12_new1":135,
 "D12_new2":315,
 "D12_new3":290,
 "D12_new4":280,
 "D12_new5":195,
 "D12_new6":205,
 "D12_new7":220,
 "D12_new8":160,
 "D12_new9":330,
 "D12_new10":230,
 "V13_new0":36,
 "V13_new1":2054,
 "V13_new2":2394,
 "V13_new3":3305,
 "D13_new0":150,
 "D13_new1":220,
 "D13_new2":265,
 "D13_new3":310,
 "D13_new4":2111,
 "D13_new5":2179,
 "D13_new6":2225,
 "D13_new7":2317,
 "D13_new8":2438,
 "D13_new9":2466,
 "D13_new10":2503,
 "D13_new11":2548,
 "D13_new12":3372,
 "D13_new13":3475,
 "D13_new14":3512,
 "D13_new15":3552,
}
# detail_id -> frame file ; venue_id -> frame file
DETAIL_FRAME = {}
for i, d in enumerate(DETAILS, 1):
    DETAIL_FRAME[f"D{i:03d}"] = d[9]
VENUE_FRAME = {"V001":"V001_venue","V002":"V002_venue","V003":"V003_venue","V004":"V004_venue",
 "V005":"V005_venue","V006":"V006_venue","V007":"V007_venue","V008":"V008_sign","V009":"V009_venue"}
VENUE_FRAME.update({"V010":"V010_venue","V011":"V011_venue","V012":"V012_venue","V013":"V013_venue",
 "V014":"V014_venue","V015":"V015_venue","V016":"V016_venue2","V017":"V017_venue","V018":"V018_venue2"})
VENUE_FRAME.update({"V019":"V_new0","V020":"V_new1","V021":"V_new2","V022":"V_new3","V023":"V_new4"})
VENUE_FRAME.update({"V024":"V4_new0","V025":"V4_new1","V026":"V4_new2","V027":"V4_new3",
 "V028":"V4_new4","V029":"V4_new5","V030":"V4_new6","V031":"V4_new7"})
VENUE_FRAME.update({"V032":"V5_new0","V033":"V5_new1"})
VENUE_FRAME.update({"V034":"V6_new0","V035":"V6_new1","V036":"V6_new2","V037":"V6_new3","V038":"V6_new4","V039":"V6_new5","V040":"V6_new6","V041":"V6_new7","V042":"V6_new8","V043":"V6_new9","V044":"V6_new10","V045":"V6_new11","V046":"V6_new12","V047":"V6_new13","V048":"V6_new14","V049":"V6_new15","V050":"V6_new16","V051":"V6_new17","V052":"V6_new18","V053":"V6_new19","V054":"V6_new20","V055":"V6_new21","V056":"V6_new22","V057":"V6_new23","V058":"V6_new24","V059":"V6_new25"})
VENUE_FRAME.update({"V060":"V7_new0","V061":"V7_new1","V062":"V7_new2","V063":"V7_new3","V064":"V7_new4","V065":"V7_new5","V066":"V7_new6","V067":"V7_new7","V068":"V7_new8"})
VENUE_FRAME.update({"V069":"V8_new0","V070":"V8_new1","V071":"V8_new2","V072":"V8_new3","V073":"V8_new4","V074":"V8_new5","V075":"V8_new6","V076":"V8_new7","V077":"V8_new8","V078":"V8_new9","V079":"V8_new10","V080":"V8_new11"})
VENUE_FRAME.update({"V081":"V9_new0","V082":"V9_new1"})
VENUE_FRAME.update({"V083":"V10_new0","V084":"V10_new1","V085":"V10_new2","V086":"V10_new3","V087":"V10_new4","V088":"V10_new5","V089":"V10_new6","V090":"V10_new7","V091":"V10_new8","V092":"V10_new9","V093":"V10_new10","V094":"V10_new11","V095":"V10_new12","V096":"V10_new13","V097":"V10_new14","V098":"V10_new15","V099":"V10_new16","V100":"V10_new17"})
VENUE_FRAME.update({"V101":"V11_new0","V102":"V11_new1","V103":"V11_new2","V104":"V11_new3","V105":"V11_new4","V106":"V11_new5","V107":"V11_new6","V108":"V11_new7","V109":"V11_new8","V110":"V11_new9"})
VENUE_FRAME.update({"V111":"V12_new0"})
VENUE_FRAME.update({"V112":"V13_new0","V113":"V13_new1","V114":"V13_new2","V115":"V13_new3"})
VENUE_FRAME.update({"V116":"V14_new0"})
VENUE_FRAME.update({"V117":"V15_new0"})
VENUE_FRAME.update({"V118":"V15b_new0","V119":"V15b_new1","V120":"V15b_new2"})
VENUE_FRAME.update({"V121":"V16_new0","V122":"V16_new1","V123":"V16_new2"})
VENUE_FRAME.update({"V124":"V17_new0","V125":"V17_new1","V126":"V17_new2","V127":"V17_new3","V128":"V17_new4","V129":"V17_new5","V130":"V17_new6","V131":"V17_new7","V132":"V17_new8","V133":"V17_new9","V134":"V17_new10","V135":"V17_new11","V136":"V17_new12","V137":"V17_new13","V138":"V17_new14","V139":"V17_new15","V140":"V17_new16","V141":"V17_new17","V142":"V17_new18","V143":"V17_new19","V144":"V17_new20","V145":"V17_new20","V146":"V17_new20","V147":"V17_new20","V148":"V17_new20","V149":"V17_new20","V150":"V17_new20"})
VENUE_FRAME.update({"V151":"V18_new0","V152":"V18_new1","V153":"V18_new2","V154":"V18_new3","V155":"V18_new4","V156":"V18_new5","V157":"V18_new6","V158":"V18_new7","V159":"V18_new8","V160":"V18_new9","V161":"V18_new10","V162":"V18_new11","V163":"V18_new12","V164":"V18_new13","V165":"V18_new14","V166":"V18_new15"})
VENUE_FRAME.update({"V167":"V19_new0","V168":"V19_new1","V169":"V19_new2","V170":"V19_new3","V171":"V19_new4","V172":"V19_new5","V173":"V19_new6","V174":"V19_new7","V175":"V19_new8"})
VENUE_FRAME.update({"V176":"V21_new0"})
# frame name -> source subdir under WORK (video 1: frames/, video 2: video2/frames2/, video 3: video3-c5BG1kABIXU/frames/)
FRAME_DIR = {}
for _f in ("V010_venue","V010_tamago","V010_hitsumabushi","V011_venue","V011_pudding","V011_milkpudding",
 "V012_venue","V012_toast2","V013_venue","V013_misokatsu","V014_venue","V014_eeldon2","V014_liversoup",
 "V015_venue","V015_skin","V015_thigh","V015_karaage","V015_wings","V016_venue2","V016_seafooddon",
 "V016_otoro","V017_venue","V017_misokatsu","V018_venue2","V018_udon2"):
    FRAME_DIR[_f] = "video2/frames2"
for _f in ("V_new0","V_new1","V_new2","V_new3","V_new4",
 "D_new0","D_new1","D_new2","D_new3","D_new4","D_new5","D_new6","D_new7","D_new8","D_new9",
 "D_new10","D_new11","D_new12","D_new13","D_new14","D_new15","D_new16","D_new17"):
    FRAME_DIR[_f] = "video3-c5BG1kABIXU/frames"
for _f in ("V4_new0","V4_new1","V4_new2","V4_new3","V4_new4","V4_new5","V4_new6","V4_new7",
 "D4_new0","D4_new1","D4_new2","D4_new3","D4_new4","D4_new5","D4_new6","D4_new7","D4_new8","D4_new9",
 "D4_new10","D4_new11","D4_new12","D4_new13","D4_new14","D4_new15","D4_new16","D4_new17","D4_new18","D4_new19",
 "D4_new20"):
    FRAME_DIR[_f] = "video4-_41VYoJwoGE/frames4"
for _f in ("V5_new0","V5_new1",
 "D5_new0","D5_new1","D5_new2","D5_new3","D5_new4","D5_new5","D5_new6","D5_new7","D5_new8","D5_new9",
 "D5_new10"):
    FRAME_DIR[_f] = "video5-lBW2-g8X1Tw/frames"
for _f in ("V6_new0", "V6_new1", "V6_new2", "V6_new3", "V6_new4", "V6_new5", "V6_new6", "V6_new7", "V6_new8", "V6_new9", "V6_new10", "V6_new11", "V6_new12", "V6_new13", "V6_new14", "V6_new15", "V6_new16", "V6_new17", "V6_new18", "V6_new19", "V6_new20", "V6_new21", "V6_new22", "V6_new23", "V6_new24", "V6_new25", "D6_new0", "D6_new1", "D6_new2", "D6_new3", "D6_new4", "D6_new5", "D6_new6", "D6_new7", "D6_new8", "D6_new9", "D6_new10", "D6_new11", "D6_new12", "D6_new13", "D6_new14"):
    FRAME_DIR[_f] = "video6-Mi8o6COkGAU/frames"
for _f in ("V7_new0", "V7_new1", "V7_new2", "V7_new3", "V7_new4", "V7_new5", "V7_new6", "V7_new7", "V7_new8",
 "D7_new0", "D7_new1", "D7_new2", "D7_new3", "D7_new4", "D7_new5", "D7_new6", "D7_new7", "D7_new8", "D7_new9",
 "D7_new10", "D7_new11", "D7_new12", "D7_new13", "D7_new14", "D7_new15", "D7_new16", "D7_new17", "D7_new18",
 "D7_new19", "D7_new20", "D7_new21", "D7_new22", "D7_new23", "D7_new24", "D7_new25", "D7_new26"):
    FRAME_DIR[_f] = "video7-GDO78xs1nTE/frames"
for _f in ("V8_new0", "V8_new1", "V8_new2", "V8_new3", "V8_new4", "V8_new5", "V8_new6", "V8_new7", "V8_new8", "V8_new9", "V8_new10", "V8_new11", "D8_new0", "D8_new2", "D8_new3", "D8_new4", "D8_new5", "D8_new6", "D8_new7", "D8_new8", "D8_new9", "D8_new10", "D8_new11", "D8_new12", "D8_new13", "D8_new14", "D8_new15", "D8_new16", "D8_new17", "D8_new18", "D8_new19", "D8_new20", "D8_new21", "D8_new22"):
    FRAME_DIR[_f] = "video8-gC8cN8Weqzk/frames"
for _f in ("V9_new0", "V9_new1", "D9_new0", "D9_new1", "D9_new2", "D9_new3", "D9_new4", "D9_new5", "D9_new6", "D9_new7", "D9_new8", "D9_new9", "D9_new10", "D9_new11"):
    FRAME_DIR[_f] = "video9-GXJAJeDhK7Q/frames"
for _f in ("V10_new0", "V10_new1", "V10_new2", "V10_new3", "V10_new4", "V10_new5", "V10_new6", "V10_new7", "V10_new8", "V10_new9", "V10_new10", "V10_new11", "V10_new12", "V10_new13", "V10_new14", "V10_new15", "V10_new16", "V10_new17", "D10_new0", "D10_new1", "D10_new2", "D10_new3", "D10_new4", "D10_new5", "D10_new6", "D10_new7", "D10_new8", "D10_new9", "D10_new10", "D10_new11", "D10_new12", "D10_new13", "D10_new14", "D10_new15", "D10_new16", "D10_new17", "D10_new18", "D10_new19", "D10_new20", "D10_new21", "D10_new22", "D10_new23", "D10_new24", "D10_new25", "D10_new26", "D10_new27", "D10_new28", "D10_new29", "D10_new30", "D10_new31", "D10_new32", "D10_new33", "D10_new34", "D10_new35", "D10_new36", "D10_new37", "D10_new38", "D10_new39", "D10_new40", "D10_new41", "D10_new42", "D10_new43", "D10_new44", "D10_new45", "D10_new46", "D10_new47", "D10_new48", "D10_new49"):
    FRAME_DIR[_f] = "video10-KmC_ZPFgGkg/frames"
for _f in ("V11_new0", "V11_new1", "V11_new2", "V11_new3", "V11_new4", "V11_new5", "V11_new6", "V11_new7", "V11_new8", "V11_new9", "D11_new0", "D11_new1", "D11_new2", "D11_new3", "D11_new4", "D11_new5", "D11_new6", "D11_new7", "D11_new8", "D11_new9", "D11_new10", "D11_new11", "D11_new12", "D11_new13", "D11_new14", "D11_new15", "D11_new16", "D11_new17", "D11_new18", "D11_new19"):
    FRAME_DIR[_f] = "video11-zpFJhkmfnAY/frames"
for _f in ("V12_new0", "D12_new0", "D12_new1", "D12_new2", "D12_new3", "D12_new4", "D12_new5", "D12_new6", "D12_new7", "D12_new8", "D12_new9", "D12_new10"):
    FRAME_DIR[_f] = "video12-Of77Y5hUjqI/frames"
for _f in ("V13_new0", "V13_new1", "V13_new2", "V13_new3", "D13_new0", "D13_new1", "D13_new2", "D13_new3", "D13_new4", "D13_new5", "D13_new6", "D13_new7", "D13_new8", "D13_new9", "D13_new10", "D13_new11", "D13_new12", "D13_new13", "D13_new14", "D13_new15"):
    FRAME_DIR[_f] = "video13-YMK3Y6eZvIs/frames"
for _f in ("V14_new0", "D14_new0", "D14_new1"):
    FRAME_DIR[_f] = "video14-DgbisOBxGnn/frames"
for _f in ("V15_new0", "D15_new0", "D15_new1", "D15_new2", "D15_new3", "D15_new4", "D15_new5", "D15_new6", "D15_new7", "D15_new8", "D15_new9"):
    FRAME_DIR[_f] = "source15-muji-maruei/frames"
for _f in ("V15b_new0", "V15b_new1", "V15b_new2"):
    FRAME_DIR[_f] = "source15b-muji-alt/frames"
for _f in ("V16_new0", "V16_new1", "V16_new2", "D16_new0", "D16_new1", "D16_new2", "D16_new3"):
    FRAME_DIR[_f] = "source16-dior/frames"
for _f in ("V17_new0", "V17_new1", "V17_new2", "V17_new3", "V17_new4", "V17_new5", "V17_new6", "V17_new7", "V17_new8", "V17_new9", "V17_new10", "V17_new11", "V17_new12", "V17_new13", "V17_new14", "V17_new15", "V17_new16", "V17_new17", "V17_new18", "V17_new19", "V17_new20", "D17_new0", "D17_new1", "D17_new2", "D17_new3", "D17_new4", "D17_new5", "D17_new6", "D17_new7", "D17_new8", "D17_new9", "D17_new10", "D17_new11", "D17_new12", "D17_new13", "D17_new14", "D17_new15", "D17_new16", "D17_new17", "D17_new18", "D17_new19", "D17_new20", "D17_new21", "D17_new22", "D17_new23", "D17_new24", "D17_new25", "D17_new26", "D17_new27", "D17_new28", "D17_new29", "D17_new30", "D17_new31", "D17_new32", "D17_new33", "D17_new34", "D17_new35", "D17_new36", "D17_new37", "D17_new38", "D17_new39", "D17_new40", "D17_new41", "D17_new42", "D17_new43", "D17_new44", "D17_new45", "D17_new46", "D17_new47", "D17_new48", "D17_new49", "D17_new50", "D17_new51", "D17_new52", "D17_new53", "D17_new54"):
    FRAME_DIR[_f] = "video15-8IQTAp88cHM/frames"
for _f in ("V18_new0", "V18_new1", "V18_new2", "V18_new3", "V18_new4", "V18_new5", "V18_new6", "V18_new7", "V18_new8", "V18_new9", "V18_new10", "V18_new11", "V18_new12", "V18_new13", "V18_new14", "V18_new15", "D18_new0", "D18_new1", "D18_new2", "D18_new3", "D18_new4", "D18_new5", "D18_new6", "D18_new7", "D18_new8", "D18_new9", "D18_new10", "D18_new11", "D18_new12", "D18_new13", "D18_new14", "D18_new15", "D18_new16", "D18_new17", "D18_new18", "D18_new19", "D18_new20", "D18_new21", "D18_new22", "D18_new23", "D18_new24", "D18_new25", "D18_new26", "D18_new27", "D18_new28", "D18_new29", "D18_new30"):
    FRAME_DIR[_f] = "video16-52TqBJdVEAg/frames"
for _f in ("V19_new0", "V19_new1", "V19_new2", "V19_new3", "V19_new4", "V19_new5", "V19_new6", "V19_new7", "V19_new8", "D19_extra_art", "D19_extra_port", "D19_extra_skytower", "D19_extra_tokugawa_museum"):
    FRAME_DIR[_f] = "video17-nQWyUkJpKdw/frames"
for _f in ("V21_new0", "D21_new0", "D21_new1", "D21_new2", "D21_new3"):
    FRAME_DIR[_f] = "video18-resoAkj99tc/frames"


def maps_url(addr):
    return "https://www.google.com/maps/search/?api=1&query=" + quote(addr)

def main():
    (REPO / "media").mkdir(parents=True, exist_ok=True)
    (REPO / "data").mkdir(parents=True, exist_ok=True)
    # --- media: copy frames to media/<id>.jpg ---
    copied = {}
    for vid, frame in VENUE_FRAME.items():
        src = WORK / FRAME_DIR.get(frame, "frames") / f"{frame}.jpg"
        dst = REPO / "media" / f"{vid}.jpg"
        shutil.copyfile(src, dst); copied[vid] = str(dst)
    for did, frame in DETAIL_FRAME.items():
        src = WORK / FRAME_DIR.get(frame, "frames") / f"{frame}.jpg"
        dst = REPO / "media" / f"{did}.jpg"
        shutil.copyfile(src, dst); copied[did] = str(dst)
    # --- Excel: exactly 2 sheets ---
    wb = Workbook()
    ws = wb.active; ws.title = "Venues"
    headers = ["venue_id","main_category","name_ja","name_zh","category","area","address","access","hours","closed","phone",
               "price_range","video_chapter","video_url","screenshot_file","google_maps_url","venue_note","source","hidden"]
    ws.append(headers)
    for v in VENUES:
        ws.append([v["venue_id"], v["main_category"], v["name_ja"], v["name_zh"], v["category"], v["area"], v["address"],
                   v["access"], v["hours"], v["closed"], v["phone"], v["price_range"],
                   f'{v["chapter_start"]}–{v["chapter_end"]}', v.get("video_url", VIDEO_URL), f"media/{v['venue_id']}.jpg",
                   v.get("google_maps_url", maps_url(v["address"])), v["note"], v["source"], v.get("hidden", "")])
    ws2 = wb.create_sheet("Details")
    h2 = ["detail_id","venue_id","item_ja","item_zh","item_type","price_jpy","price_note","tried_by_host",
          "host_verdict","evidence_timestamp","evidence_quote","screenshot_file","note","hidden"]
    ws2.append(h2)
    for i, d in enumerate(DETAILS, 1):
        ws2.append([f"D{i:03d}", d[0], d[1], d[2], d[3], d[4], d[5], (d[11] if len(d) > 11 else "是"), d[6], d[7], d[8],
                    f"media/D{i:03d}.jpg", d[10], (d[12] if len(d) > 12 else "")])
    hdr_fill = PatternFill("solid", fgColor="1F3864"); hdr_font = Font(bold=True, color="FFFFFF")
    for sheet, widths in ((ws, [10,10,28,22,16,12,42,30,34,22,14,22,13,40,18,60,60,50,10]),
                          (ws2, [11,10,30,26,12,11,52,12,16,12,72,18,72,10])):
        for cell in sheet[1]:
            cell.fill = hdr_fill; cell.font = hdr_font; cell.alignment = Alignment(wrap_text=True, vertical="top")
        sheet.freeze_panes = "A2"; sheet.auto_filter.ref = sheet.dimensions
        for j, w in enumerate(widths, 1):
            sheet.column_dimensions[get_column_letter(j)].width = w
        for row in sheet.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical="top")
    xlsx = REPO / "data" / "travel-go-where.xlsx"
    wb.save(xlsx)
    # --- data.json (same data, for the web fallback) ---
    data = {"video": {"title": VIDEO_TITLE, "url": VIDEO_URL, "channel": CHANNEL,
                      "published": "2026-10-02", "duration": "35:37", "video_id": "TXcEgVk4Hto"},
            "videos": [{"title": VIDEO_TITLE, "url": VIDEO_URL, "channel": CHANNEL,
                        "published": "2026-10-02", "duration": "35:37", "video_id": "TXcEgVk4Hto"},
                       {"title": VIDEO2_TITLE, "url": VIDEO2_URL, "channel": CHANNEL2,
                        "published": "2026-02-16", "duration": "16:08", "video_id": "IZIaltcpvUw"},
                       {"title": VIDEO3_TITLE, "url": VIDEO3_URL, "channel": CHANNEL3,
                        "published": VIDEO3_PUBLISHED, "duration": VIDEO3_DURATION, "video_id": "c5BG1kABIXU"},
                       {"title": VIDEO4_TITLE, "url": VIDEO4_URL, "channel": CHANNEL4,
                        "published": VIDEO4_PUBLISHED, "duration": VIDEO4_DURATION, "video_id": "_41VYoJwoGE"},
                       {"title": VIDEO5_TITLE, "url": VIDEO5_URL, "channel": CHANNEL5,
                        "published": VIDEO5_PUBLISHED, "duration": VIDEO5_DURATION, "video_id": "lBW2-g8X1Tw"},
                       {"title": VIDEO6_TITLE, "url": VIDEO6_URL, "channel": CHANNEL6,
                        "published": VIDEO6_PUBLISHED, "duration": VIDEO6_DURATION, "video_id": "Mi8o6COkGAU"},
                       {"title": VIDEO7_TITLE, "url": VIDEO7_URL, "channel": CHANNEL7,
                        "published": VIDEO7_PUBLISHED, "duration": VIDEO7_DURATION, "video_id": "GDO78xs1nTE"},
                       {"title": VIDEO8_TITLE, "url": VIDEO8_URL, "channel": CHANNEL8,
                        "published": VIDEO8_PUBLISHED, "duration": VIDEO8_DURATION, "video_id": "gC8cN8Weqzk"},
                       {"title": VIDEO9_TITLE, "url": VIDEO9_URL, "channel": CHANNEL9,
                        "published": VIDEO9_PUBLISHED, "duration": VIDEO9_DURATION, "video_id": "GXJAJeDhK7Q"},
                       {"title": VIDEO10_TITLE, "url": VIDEO10_URL, "channel": CHANNEL10,
                        "published": VIDEO10_PUBLISHED, "duration": VIDEO10_DURATION, "video_id": "KmC_ZPFgGkg"},
                       {"title": VIDEO11_TITLE, "url": VIDEO11_URL, "channel": CHANNEL11,
                        "published": VIDEO11_PUBLISHED, "duration": VIDEO11_DURATION, "video_id": "zpFJhkmfnAY"},
                       {"title": VIDEO12_TITLE, "url": VIDEO12_URL, "channel": CHANNEL12,
                        "published": VIDEO12_PUBLISHED, "duration": VIDEO12_DURATION, "video_id": "Of77Y5hUjqI"},
                       {"title": VIDEO13_TITLE, "url": VIDEO13_URL, "channel": CHANNEL13,
                        "published": VIDEO13_PUBLISHED, "duration": VIDEO13_DURATION, "video_id": "YMK3Y6eZvIs"},
                       {"title": VIDEO14_TITLE, "url": VIDEO14_URL, "channel": CHANNEL14,
                        "published": VIDEO14_PUBLISHED, "duration": VIDEO14_DURATION, "video_id": "DgbisOBxGnn"},
                       {"title": VIDEO15_TITLE, "url": VIDEO15_URL, "channel": CHANNEL15,
                        "published": VIDEO15_PUBLISHED, "duration": VIDEO15_DURATION, "video_id": "8IQTAp88cHM"},
                       {"title": VIDEO16_TITLE, "url": VIDEO16_URL, "channel": CHANNEL16,
                        "published": VIDEO16_PUBLISHED, "duration": VIDEO16_DURATION, "video_id": "52TqBJdVEAg"},
                       {"title": VIDEO17_TITLE, "url": VIDEO17_URL, "channel": CHANNEL17,
                        "published": VIDEO17_PUBLISHED, "duration": VIDEO17_DURATION, "video_id": "nQWyUkJpKdw"},
                       {"title": VIDEO18_TITLE, "url": VIDEO18_URL, "channel": CHANNEL18,
                        "published": VIDEO18_PUBLISHED, "duration": VIDEO18_DURATION, "video_id": "resoAkj99tc"}],
            "venues": [{**v, "screenshot": f"media/{v['venue_id']}.jpg",
                        "google_maps_url": v.get("google_maps_url", maps_url(v["address"])), "hidden": v.get("hidden", ""),
                        "video_url": v.get("video_url", VIDEO_URL)} for v in VENUES],
            "details": [{"detail_id": f"D{i:03d}", "venue_id": d[0], "item_ja": d[1], "item_zh": d[2],
                         "item_type": d[3], "price_jpy": d[4], "price_note": d[5], "tried_by_host": (d[11] if len(d) > 11 else "是"),
                         "host_verdict": d[6], "evidence_timestamp": d[7], "evidence_quote": d[8],
                         "screenshot": f"media/D{i:03d}.jpg", "note": d[10], "hidden": (d[12] if len(d) > 12 else "")} for i, d in enumerate(DETAILS, 1)]}
    (REPO / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"venues={len(VENUES)} details={len(DETAILS)} media={len(copied)} xlsx={xlsx} size={xlsx.stat().st_size}")
    print("media files:", sorted(p.name for p in (REPO/'media').glob('*.jpg')))

if __name__ == "__main__":
    main()
