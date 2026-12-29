# 貓咖工作包（貓咪造咖 Claude Code）

給貓咪造咖企劃組的 Claude Code 起手包：一份共用規範（CLAUDE.md 種子）＋ 企劃、發想、查 code 用的 skills。
一個人學會的，變成全組共用；壞了說一聲，維護人修好推上來，大家說「工作包更新」就同步。

- 維護人：Nia
- 倉庫：https://github.com/niachien-commits/neko-starter-kit（公開，下載不用帳號）

## 最快安裝法

電腦有 git 就行，不用帳號、不用金鑰。把下面整段貼給你的 Claude Code：

```
幫我安裝貓咖工作包：https://github.com/niachien-commits/neko-starter-kit
步驟：1. git clone 到 %USERPROFILE%\neko-starter-kit（Mac 是 ~/neko-starter-kit）
2. 讀 neko-starter-kit\skills\neko-kit-setup\SKILL.md，照「安裝」流程做：
   先健檢我現有的 CLAUDE.md 和 skills；我沒有的 skill 用捷徑連過去、
   CLAUDE.md 只在標記區塊裡加共用規範（原內容不動）；我自己改過的東西不要碰，
   有同名或衝突的只列出來讓我選。最後問我本機檔案放哪、內部網址是什麼，寫進本機設定檔。
```

（`%USERPROFILE%` 指你的使用者資料夾，例如 `C:\Users\你的帳號`；Claude 會自己換算。）

裝完重開 Claude Code 一次。

## 包內容

| 類別 | skill | 用途（講人話就會觸發） |
|---|---|---|
| 企劃 | neko-sop | 「XX 要怎麼做」「改版流程」「建 PID／發單／上線怎麼弄」「這段期間哪幾天要推播」「禮包版號更新」「幫我填公佈欄後台」「上線後處理最終版企劃」→ SOP 目錄＋重點，細節當場讀新寶典 |
| 企劃 | neko-prd | 「幫我寫 XX 的企劃／規格」→ 照部門格式出 PRD 初稿 |
| 企劃 | neko-flow | 「畫 XX 的流程圖」「幫我看這張流程圖」→ drawio 檔 |
| 企劃 | neko-check | 「檢查／核對／比對」→ 真的打開來源逐項核、附出處 |
| 企劃 | neko-req-fill | 「這版要填哪些表」「幫我填美術需求／模組表／廣宣」→ 只填需求表，不碰總表 |
| 企劃 | neko-translate | 「幫我翻譯」「多語系表還有哪些沒翻」→ 照固定口氣與譯名中翻英 |
| 企劃 | neko-version-content | 「v1.xx 有哪些內容」「這版還有什麼沒翻」「幫我標色」→ 對時程表、模組表、美術需求、企劃查漏 |
| 企劃 | neko-push-setup | 「幫我設定推播」「把 X/X～X/X 的推播設進後台」→ 推播表有文案的列設進推播後台（中英各一筆、24 小時內不設）、逐字核對、推播表打勾 |
| 企劃 | neko-version-mail | 「設定信件」「這版信件幫我設」「檢查信件有沒有漏設」→ 照推播表把走期內的公開信設進信件後台（先給你看清單、時間防呆、逐封核對、確認後打勾） |
| 企劃 | neko-event-log | 「填寫事件紀錄」「幫我整理 v1.xx 的產品事件」→ 上線日整版清單＋每個開檔日各一筆，照後台歷代格式整理好、查重複、自己負責的版本可替每個開檔日設單次排程 |
| 企劃 | neko-upload-sheet | 「上傳表」「傳表」→ 日期資料夾裡的總表 csv 取代遊戲 `Assets\Editor\CSV` 同名檔、移到［已傳］；沒有同名檔只回報（SVN commit 自己按） |
| 發想 | neko-ideate | 「發想 N 個 XX」→ 貓咪、裝扮、美食、設施、魚、花、活動收集物都在這支 |
| 發想 | neko-story | 「幫我寫 XX 的故事」→ 顧客故事對話與對稿 |
| 發想 | neko-pixel-art | 「幫我畫場景／設施／門牌」 |
| 查 code | neko-code | 「遊戲現在 XX 怎麼運作」→ 查最新版 code 並附出處 |
| 工作包 | neko-kit-setup | 「工作包更新」「工作包健檢」 |
| 工作包 | neko-kit-feedback | 「回報異常」「這支想改」→ 產出固定格式回報單 |

共用規範在 `CLAUDE.starter.md`（講人話、企劃不自創、查證附出處、改檔前備份等）。

## 平常怎麼用

| 你說 | Claude 做什麼 |
|---|---|
| 工作包更新 | 拉最新版 → 摘要這次改了什麼 → 新 skill 接上捷徑、共用規範區塊換新 |
| 工作包健檢 | 只檢查不安裝：捷徑有沒有斷、有沒有重複或衝突，列建議給你選 |
| 回報異常 | 某支 skill 壞了／結果不對 → 產出回報單，貼給維護人 |
| 這支想改 | skill 沒壞但不順手 → 產出建議單，貼給維護人 |

## 三件事先講清楚

1. **你自己的東西不會被蓋掉**：升級只動「捷徑」和 CLAUDE.md 裡 `neko-kit` 標記區塊；你自己的 skill、你在區塊外寫的規則、你的路徑設定檔都不碰。同名衝突一律列出來讓你選，動之前先備份。
2. **規則改一處就生效**：skill 是捷徑連到這個資料夾，升級後全組同一版；企劃範本、資料表都放 Notion／Google 試算表，skill 只寫「去哪讀」。
3. **機密不進倉庫**：倉庫是公開的。金鑰、Notion 憑證各自存在自己電腦；內部網址、本機路徑寫在各自的 `~/.claude/neko-kit.local.md`；未上線企劃內容、同事名字一律不放，工作包只寫「去哪讀」。維護人每次推之前跑 `scripts/scan_secrets.sh` 掃一遍。

## 已知限制

- skill 裡提到的本機檔（花色表、裝扮表、catcafe 資料夾等）和內部網址（時程表、美術需求表、Notion 等），安裝時會問你，寫進 `~/.claude/neko-kit.local.md`。找不到時 Claude 會問你，不會亂猜。
- neko-code 需要本機有遊戲 code（`C:\CatCafe<版本號>`）；沒有就只能用其他 skill。
- Notion 寫入工具不在這包，照舊用部門既有的 Notion 工具。
