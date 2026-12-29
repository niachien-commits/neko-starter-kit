---
name: neko-push-setup
description: >-
  「貓咪造咖」把推播表上寫好的推播設進推播後台。使用者說「設定推播」「幫我填推播後台」「把 X/X～X/X 的推播設進去」
  「這版推播幫我設」「檢查推播有沒有漏設」時一律使用。規定哪幾列要設、中英文各一筆、24 小時防呆、小圖怎麼處理、
  逐字核對、最後幫推播表打勾。只排哪幾天推、或只寫文案，用 neko-sop 的 push-schedule.md、push-copy.md；設定信件用 neko-version-mail，不用這支。
---

# 設定推播（推播表 → 推播後台）

推播會發到全體玩家手機，發出去收不回來。**有不確定就停下來問**，每次都重新讀表和後台，不沿用上次的結果。

## 要先有的東西

- `~/.claude/neko-kit.local.md` 裡的「新寶典（改版SOP、其他SOP）」（推播是它的分頁）、「推播後台」、「推播後台 server 選項」、「時程表（時程規劃）」。沒有就問使用者。
- 已登入推播後台的 Chrome（Claude in Chrome）。沒登入 → 請使用者自己登入，不要代打帳密。

## 規則

1. **推播表現在有文案的列才設**（C 中文、D 英文都有字）。「常態」沒文案、「XX排程推播」都不設：沒文案的由信件後台發信時一起推；排程推播後台「排程推播」頁已設好每月重複。
2. **24 小時內會發送的不設**，列出來告訴使用者。
3. **每則設兩筆**：中文一筆、英文一筆，用「語言偏好」分開。只設一筆或沒選語言，玩家會收到錯的語言或收到兩次。
4. 文案照表上逐字貼，包含 emoji、標點、換行，只去掉頭尾多的空白和換行。覺得文案有問題 → 告訴使用者，不要自己改。
5. 後台已經有同一時間、同一語言的貓咪造咖推播 → 不重複設。同一天已有同一個活動、只是時間不同的 → 先問使用者。
6. 只動貓咪造咖的推播。列表裡有其他遊戲的，不要碰它們的「編輯」「刪除」。

## 後台欄位怎麼填（一般推播 → 新增）

| 欄位 | 填什麼 |
|---|---|
| 遊戲 | 貓咪造咖組合（含安卓、iOS，不要另外選單一平台） |
| 推播server | 本機設定檔「推播後台 server 選項」寫的那個 |
| 推播類型 | 單次 |
| 日期 | 推播表 A 欄日期＋H 欄發送時間 |
| 標題 | 留空 |
| 文案 | C 欄或 D 欄 |
| 小圖 | 見下面「小圖」 |
| 指定群組 | 留空 |
| 推播條件 | 按＋ →「[貓咖專用] 語言偏好」→ 中文 (zh-hant) 或 英文 (en) |
| 無視玩家是否關閉通知（強制發送） | 不開 |

### 小圖

部門想改成不放圖，但 2026-12-15 實測：貓咪造咖小圖留空會跳「小圖沒有設定」，存不進去。

1. 清單的小圖欄先寫「待試存」，**使用者確認清單後**，在步驟 4 設第一筆時留空試存。存得進去 → 這就是正式的第一筆，不要再新增一次；其他也都不放圖，並告訴使用者這支 skill 可以更新了。
2. 跳錯誤 → 告訴使用者，問要「先放舊圖」還是「等工程開放」。**不要繞過後台檢查**硬存。
3. 放舊圖：該列 I 欄有圖就用那張；沒有就從推播表 I 欄過去貓咖用過的圖挑同類的（簽到用簽到的、夾夾樂用夾夾樂的、聖誕用雪景、跨年用煙火、魚用海）。先打開看過圖，並確認網址開得起來。

## 步驟

### 1. 讀推播表，列出要設的

- 確認起訖日，**要含年份**（沒給就問；表上有歷年紀錄，年份不符的列不要）。讀「推播」分頁範圍內每一列，表頭照第 2 列核對：A 日期｜B 項目｜C 中文｜D 英文｜E 信件獎勵｜H 發送時間｜I 圖｜J PM｜K 設定｜L 信件。
- **對時程表**：每則活動的推播時間要在活動上線之後、結束之前。對不上 → 列給使用者。
- **查重複發送**：有文案的列走推播後台，那天就算有信件獎勵（E 欄），信件後台也不能再勾推播；回報時要提醒負責信件的人。時程表寫「用信件後台推」的（常見是連假登入信件），推播表又有文案 → 問使用者在哪邊設。兩邊都設，玩家會收到兩次。
- 只有中文或只有英文、發送時間空白 → 列出來問，不要自己補。
- K 已打勾但後台找不到那則 → 列出來問，不要直接補設。

### 2. 讀後台現有的推播

- 「一般推播」看未來的，篩選遊戲「貓咪造咖組合」；裡面「叮咚～信件裡有禮物」這類沒圖的，是信件後台產生的信件推播，不要動；它跟要設的推播同一天 → 會重複，問使用者；「排程推播」確認每月 1／3／5／28 號的中英文都還在，**並看「日期結尾」有沒有快到期的**（中文、英文各自有結尾日期，曾經只有一邊會到期）。快到期 → 告訴使用者，不自己改。

### 3. 列清單給使用者確認

- 表格：日期時間｜項目｜中文｜英文｜小圖；下面列「不設的」和原因、「要你決定的」。
- 使用者已經說「直接設」→ 沒有要決定的事就不用再等。
- 使用者回答後**重讀一次推播表**：對方可能邊看邊刪改，以表上現在的為準。

### 4. 先設一筆，確認後再設其他的

1. 按「新增」→ 照上面欄位填 → 截圖看一次 → 按「新增或更新」。
2. 回列表確認：時間、語言、文案、圖都對，而且只多一筆。
3. 其他的可以用下面的程式逐筆存，**`ROWS` 要把剛才手動存的那則也放進去**，用來確認程式認得出已存在的。它用的是頁面自己的儲存功能，後台檢查照樣會跑。

在「一般推播」頁，用 Chrome 的 javascript_tool 執行（`ROWS` 換成清單；文案換行寫 `\n`）：

```js
window.SERVER_NAME = '本機設定檔的 server 選項';
window.ROWS = [ // 第一則放剛才手動存的那則； [日期時間, 小圖網址, 中文, 英文]
  ['2027-01-05T18:10', '小圖網址', '第一行\n第二行', 'Line 1\nLine 2'],
];
window.vm = document.querySelector('#exampleModal').__vue__;
window.page = vm.$parent;
window.GAME = modalSetting.gameOptions.find(o => o.name.includes('貓咪造咖組合')).value;
window.SERVER = [...document.querySelectorAll('#exampleModal option')].find(o => o.text.trim() === SERVER_NAME).value;
window.wait = ms => new Promise(r => setTimeout(r, ms));
window.mine = async () => { await page.getMessage(); await wait(1200);
  return page.message.filter(m => (m.config.filter_extra['application.app_id'] || []).includes(GAME)); };
window.make = (r, lang) => ({ notification_type: 'single', processServer: SERVER, ctime: r[0], dtime: r[0],
  msg_id: '', isActive: 1, isDeleted: 0, config: {
    filter_items: { 'member.catcafe_lang': lang }, filter_extra: { loopDetail: null, 'application.app_id': [GAME] },
    small_pic: r[1], title: '', content: (lang === 'en' ? r[3] : r[2]).trim(), testMode: true, iOSSandbox: false,
    ignoreNotifyOff: false, ignoreCache: false, skipCache: false, assignGroups: '' } });
window.count = async (r, lang) => (await mine()).filter(m => moment(m.ctime).isSame(moment(r[0]), 'minute') && m.config.filter_items['member.catcafe_lang'] === lang).length;
JSON.stringify({ GAME, SERVER, 後台總筆數: (await mine()).length, 第一則中文: await count(ROWS[0], 'zh-hant') });
```

**怎麼算對**：`第一則中文` 是 1，`後台總筆數` 等於畫面上篩選貓咪造咖後的筆數。不對 → 不要跑下一段，改用畫面手動填（程式認不出已存在的，會重複設）。

```js
const log = []; let stop = false;
for (const r of ROWS) for (const lang of ['zh-hant', 'en']) {
  if (stop) break;
  if (!(moment(r[0]).diff(moment(), 'hours', true) > 24)) { log.push(r[0] + ' 24 小時內或時間錯，跳過'); continue; }
  if (await count(r, lang)) { log.push(r[0] + ' ' + lang + ' 已存在，跳過'); continue; }
  page.modal = make(r, lang); await vm.$nextTick(); vm.saveMessage();
  let n = 0; for (let i = 0; i < 5 && !n; i++) n = await count(r, lang);
  log.push(r[0] + ' ' + lang + (n === 1 ? ' OK' : ' 失敗 ' + n)); if (n !== 1) stop = true;
}
log.join('\n');
```

- 一次約 4～5 則，分批跑，避免逾時。逾時了 → 先重新整理、看列表存了幾筆，再接著跑（已存在的會自動跳過）。
- `testMode: true` 是後台每一筆的預設值，過去正常發送的也是 true，不用改。
- 有一筆失敗就停，截圖看錯誤訊息，並**先到列表看它是不是其實已經存進去**，再決定要不要重跑。頁面改版、程式抓不到東西 → 改用畫面手動逐筆填。

### 5. 核對

- 重新整理後台，讀回範圍內全部貓咪造咖推播：筆數＝則數 × 2（不算信件後台產生的「叮咚～」那種）；每一則中英文各一筆；時間、文案（用程式逐字比對推播表）、圖、欄位都對。
- 另外派一個新的 subagent 唯讀驗收，不採信自己的檢查。
- 不對 → 只改自己這次設的那幾筆；要刪除先問使用者。

### 6. 推播表打勾

- 問使用者要不要勾（已經說過要勾就直接做）。**只勾有設進後台的列**的 K「設定」；L「信件」不動。
- 打勾前重讀列號，並關掉自己開著的同一份表；打勾後隔 30 秒讀回，確認沒被蓋掉。
- 提醒使用者：推播表開著的話先按 F5 再點儲存格。

### 7. 回報

設了幾則幾筆、最早哪一則幾點發、沒設的和原因、小圖用什麼、要使用者處理的事（例如請信件負責人不要再勾推播、排程推播快到期）。
