---
name: neko-translate
description: >-
  「貓咪造咖（Neko Café）」中文→英文翻譯。使用者說「幫我翻譯」「翻成英文」「多語系表還有哪些沒翻」
  「這幾句英文怎麼寫」時一律使用。內含固定口氣規則、標點規則、佔位符處理、多語系翻譯表要翻哪些分頁與格子、
  固定譯名表。要查某版本還有哪些內容沒翻，先用 neko-version-content 找出範圍再回來翻。
---

# 貓咪造咖 中→英翻譯

## 一、翻譯前先查

1. **多語系翻譯表**（網址見 `~/.claude/neko-kit.local.md` 的「多語系翻譯表」）。用已登入的 Chrome 讀。
2. 同一份表的 `StringTable` 分頁（A 欄中文、E 欄英文，約 1.2 萬筆）：**中文完全相同的，直接沿用既有英文**。
3. 下方「固定譯名」。
4. 查不到譯名的專有名詞：給候選譯名並標「（新譯名，待確認）」，不要自己定案沿用；使用者確認後才算數。

## 二、要翻哪些格

- 只翻這 8 個分頁：裝扮、顧客、釣魚&水族館、活動、其他_翻譯、親密度_翻譯、好友_翻譯、公佈欄&Log。其他分頁不動。
- 只翻標頭是「English(en)」或「英文」的欄；**該格是空的、而且左邊那欄的中文有字**才翻。
- 每個英文欄的中文來源＝它左邊那一欄。標頭可能在第 2 或第 3 列，各表不同，先確認。
- **已有內容的格子一律不覆蓋。**
- 寫進表之前先把譯文給使用者看，同意了才寫。

## 三、口氣與規則

- 口語、道地、像日常對話的英文，符合可愛貓咪咖啡廳的調性。不要直譯。
- **不用破折號（—）**：直接句號結束或改寫。
- **絕不用波浪號（~）**：依語氣改成 ! 或 .。
- 不用 emoji，改成能表達語氣的標點。**例外：推播文案的 emoji 原樣保留。**
- 原文有「？」「！」，英文保留 ? / !。
- 稱謂「老闆，」→ "Hey," 或直接省略。
- 該斷句就斷，補上句號，讓文法正確。
- 盡量用縮寫（it's、you're、I'll）。
- 精簡，但保留原意。
- café 一律寫 cafe。
- **美食敘述**：要是通順的完整句子，不要用逗號串一堆片語。
- **佔位符與標籤原樣保留**：`{0}`、`%s`、`\n`、`<color=...>...</color>` 照抄進譯文、放在語意合理的位置；絕不翻譯、改寫或刪掉標籤本身。
- **格內多行**：原文一格內有換行，譯文同格保留相同行數。
- 輸出可直接貼進試算表：一列一句，只給英文，不附中文。
- 完整公規（字數參考、各類細節）在新寶典「其他SOP」的「多語系公規」與 AI 翻譯 prompt 段落（網址見 `~/.claude/neko-kit.local.md` 的「新寶典（改版SOP、其他SOP）」）；和本檔有出入時以新寶典為準，並回報維護人更新本檔。

### 大小寫

| 情境 | 寫法 | 例 |
|---|---|---|
| 美術字標題、彈窗標題 | 全大寫 | NEW CUSTOMER |
| 副標題、對話、道具名稱（裝扮、美食、設施、魚、動作、禮物） | 只有第一個字大寫 | Happy birthday |
| 遊戲內貓咪名稱、設施總覽的風格名稱、單則故事標題 | 每個字開頭大寫 | Blooming Moon |

貓咪名稱：**新貓一律每個字開頭大寫**（Galaxy Cat、Ding-Dong Meow）。StringTable 實際狀況：Cat_0089 以前的舊貓是只有第一個字大寫（Virgo cat），2026-11 上線的 Cat_0090 起全部改成每個字開頭大寫，和新寶典 AI 翻譯指令一致；多語系公規那條是舊寫法。舊貓的既有英文不要回頭改。

美術字標題遇到放不下的情況可例外，盡量全大寫。

### 句號

- 只有一句的不加句號（其他標點照留）。
- 一律不加句號：懸浮提示、任務。
- 一律加句號：說明文（大頭貼、BGM、貓咪、顧客、美食、裝扮、釣魚裝備等）。

### 格式

- 斜體用 `<i>…</i>`：顧客心裡話、強調、動作、顏文字。例：`<i>(Takes a big gulp of coffee)</i>`
- 時間縮寫：{0}分→{0}M、{0}時→{0}H、{0}天→{0}D；非縮寫情境用完整單字；生日寫「June 3」。
- 付費按鈕只放圖示＋金額；後面有「升級」這類字要保留。
- 設施 ID 含 `_selfservice_` 的，在「self-serve area」前加 `<br>`（例：聖魔自助區→`Divine Demonic<br>self-serve area`），仍是一列一句。
- 設施名稱結尾沿用固定詞：building, house, castle, sidewalk, path, chair, seat, door, gate, entrance, counter, table for two, table for four, bar counter, drinks counter, coffee machine, service area, dessert counter, wall, backdrop, wallpaper, flooring, island, oven, fridge, sink, dumbwaiter, rug, partition, stage, platform, fence, umbrella。
- 名稱裡兩個形容詞不要直接並列直譯，合成一個或挑最貼切的；偏好有畫面感的英文，不要逐字翻。
- 每版 QA 完測前全域替換：`'`→`’`、`…`→`...`、`" "`→`“ ”`。
- 以不動中文版面、英文不爆框為原則；長度和過往同類翻譯差不多。

### 用詞

- 玩家視角的「貓咪造咖／咖啡廳」→ Catfe；貓咪對話裡的「咖啡廳」→ Cafe。
- 「老闆／玩家」→ Meownager。
- 員工獲得裝扮→ NEW COSMETIC；老闆獲得造型→ NEW OUTFIT。Cosmetic 指面向玩家的員工穿戴物；Outfit 指面向貓咪的穿著物稱呼，或專指老闆造型；裝扮禮包不要用 outfit（避免玩家誤以為是老闆造型）。
- 「XX貓」→ XX Cat；「XX喵」→ XX Meow（每個字開頭大寫）。若 PID 已建，以 PID 的譯名為準。
- 角色（顧客）名稱不要自己翻，照 StringTable 或新寶典 prompt 的角色名單。
- 禮包名稱格式：貓咪禮包「Limited XXX Pack」／說明「Get the Limited Edition XXX!」；老闆造型「Meownager XXX Outfit」或「XXX Meownager Outfit」；老闆動作「XXX Emote」；三種道具禮包用 (S)(M)(L)；Package 一律改 Pack。
- 禮包譯名字數上限：名稱 iOS 30／An 55 字元；說明 iOS 45／An 200 字元。
- LocalStringTable 的方括號標記（如 `[show]`、`[r]`、`[w]`）不能改，只翻括號外的中文。
- 推播英文單行不超過表格欄寬，最多兩行。
- 遊戲內信件標準文案：標題「禮物來囉！」→ Gift!；內文「送您活動積分～」→ Event Points for you!

### 範例

- 「老闆～今天的特調也太好喝了吧！」→ "Hey, today's special is amazing!"
- 「限時開放中，錯過就要再等一年喔！」→ "Limited time only. Miss it and you'll wait a whole year!"
- 「新品上市——快來嚐鮮」→ "New item just dropped. Come try it!"
- ❌ 太直譯：「限時開放中」→ "Limited time is opening"

## 四、固定譯名

以 `StringTable` 為準；下面是常用的，翻新內容一律比照。

**系統用語**：美食→Dish｜占卜→Vision｜裝扮→Cosmetics｜商城→Store｜裝飾物→Decoration｜星級→Star Level｜稀有訪客→Rare Guest｜老闆→Meownager｜食譜→Recipes｜親密度→Bond｜好感等級(0)→Bond Level (0)｜章節／章節任務→Chapter｜成就→Achievements｜舒適度→Comfort｜魚悅度→Fish Happiness｜員工→Staff｜職位→Jobs｜蒐集冊→Album｜任務→Tasks｜兌換碼→Redemption Code｜喵鑽→Meow Diamonds｜喵幣→Meow Coins｜占卜券→Ticket｜黃金占卜券→Gold Ticket｜肥肚值→Fat Belly Value｜顧客衣櫥→Customer Wardrobe｜精選→Featured｜珍藏→Vault｜時光交易師→Time Trader Boutique｜里程碑→Milestones｜生涯→Career｜經營→Management｜蒐集→Collection｜稱號→Title｜稱號圖→Background｜展示背景→Backdrop｜徽章→Badge｜大頭貼→Avatar｜體力→Stamina｜小石光→Time Crystals｜萬用碎片→Universal Shards｜小魚乾→Fish Cookie｜黃色小鴨→Yellow Ducky｜紫色小鴨→Purple Ducky｜喵喵積分→Meow Points｜星星積分→Star Points｜貓罐頭→Cat Food｜活動積分→Event Points｜釣魚幣→Fishbits

**活動模組**：通行證→Catfe Pass（同介面附近可簡稱 the Pass）｜釣魚通行證→Fishing Pass｜喵語秘盒→Meow Secret Box｜大富翁→Meownopoly｜拼圖博物館→Pawzzle Museum（Pawzzle）｜敲敲樂→Bonk Box（Bonks）｜夾夾樂→Paw Claw｜喵餐車→Meow Food Truck｜登入活動→Login Event

**彈窗標題（全大寫）**：新菜單→NEW DISH｜新裝扮→NEW COSMETIC｜新設施→NEW DECOR｜新動作→NEW EMOTE｜新造型→NEW OUTFIT｜新花色→NEW FUR STYLE｜新魚種→NEW CATCH｜新顧客→NEW CUSTOMER｜新BGM→NEW BGM｜隱藏獎勵→HIDDEN REWARD｜新稱號→NEW TITLE｜新徽章→NEW BADGE｜新稱號圖→NEW BACKGROUND｜恭喜獲得→Congrats

**StringTable 既有**：Q版→Cutesy｜星月→Star and moon｜兔耳→bunny ears｜蝴蝶結→bow｜權杖→scepter｜滿月→full moon｜新月→new moon｜葡萄→grape｜石虎→Clouded leopard（物種條目用 Formosan Clouded Leopard）

**裝扮表定案譯名**：彼岸／彼岸花→Spider lily｜月使／使者→Moon envoy｜暮影→Dusk shadow｜月華→Moonlight｜紫霄→Violet sky｜紫霞→Violet glow｜紫曜→Violet radiance｜三日月→Crescent moon｜金月→Golden moon｜鰲拜→Oboi｜官帽／官服→court hat / court robe｜翡翠→Jade｜緋紅→Crimson｜蒼蘭→Azure｜粉嫩→Pink｜法陣／陣→sigil

新譯名經使用者確認後，走 neko-kit-feedback 回報給維護人補進這張表。

## 五、交件

- 一列一句的英文清單（可直接貼），新譯名標「（新譯名，待確認）」。
- 寫進表後重新讀表，逐格比對有沒有跑位、有沒有蓋到原本有字的格子。
