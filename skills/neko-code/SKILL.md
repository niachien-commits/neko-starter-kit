---
name: neko-code
description: 討論「貓咪造咖（Neko Café）」的遊戲機制、系統規則、現有功能行為時使用。包含：PM 問「目前遊戲怎麼做／XX 的規則是什麼／幫我看 code」、設計新系統要對照現有機制（如社交、任務、紅點、離線收益、存檔同步）、或要驗證任何「遊戲現在是這樣運作」的描述。觸發後自動定位最新版遊戲 code 資料夾並以 code 為準回答。若目的是產出 PRD／企劃文件本體，用 neko-prd；寫作中需要查證現況時，在 neko-prd 流程內套用本 skill 的查證規則。
---

# neko-code：貓咪造咖 code 查證

## 第一步：定位最新版 code 資料夾（每次都要做）

遊戲 code 資料夾**每版會換路徑**，命名規則：`C:\CatCafe<版本號>`（如 CatCafe1200 = v1.20，CatCafe1210 = v1.21，依此類推）。

用以下指令找出現存版本（**不要**用 Glob 掃 C:\ 根目錄，會 timeout）：

```
PowerShell: Get-ChildItem C:\ -Directory -Filter "CatCafe*" | Sort-Object Name
Bash:       ls -d /c/CatCafe* 2>/dev/null
```

- **取版本號最大**的資料夾為現行版。
- 驗證 `<資料夾>\Assets\Scripts` 存在才算有效。
- 若版本號最大的資料夾沒有 `Assets\Scripts`，依版本號往下試次大的；全部無效才問 PM。
- 若找不到任何 CatCafe 資料夾 → 問 PM 目前 code 放哪，不要猜。
- 本 skill 內所有舊路徑（含下方地圖）僅供參考，一律以當次定位結果為準。

## 核心規則：無 code 佐證，不做行為宣稱

1. 任何「遊戲目前如何運作」的描述，**先查 code 再回答**，並附出處 `檔案路徑:行號`。
2. 憑記憶或推測的內容必須標明「未驗證」。過去多次教訓：摸魚冷卻、離線收益定義、花露水來源都曾憑印象講錯，被 code 打臉。
3. 記憶或本檔案中的行號可能因版本更新失效——引用前重新確認。
4. 廣度搜尋（「找出 XX 系統在哪」「整理 XX 規則」）→ 派 Explore subagent；已知檔案的定點查證 → 直接 Grep/Read。subagent 回報後，關鍵結論仍要自己抽查原始碼核實（不採信單一轉述）。
5. 查無結果時，先區分「client code 沒有」與「邏輯在 server 端」：次數、重置、好友互動結果多為 server 權威，client 只看得到 API 呼叫（`GSWebRequest\*`）。此時回答「client 端僅見 API 呼叫 X，實際規則在 server，無法從本機 code 驗證」，不要下「遊戲沒有這功能」的結論。

## 常用入口地圖（v1.20 時期整理，路徑相對於 Assets\Scripts\）

⚠️ 表中括號內的行為摘要（如「5分鐘/60%機率」）是 v1.20 時期的驗證結果，**只能當搜尋線索，不可直接引用回答**——回答 PM 前一律在現行版 code 重新確認並附新出處。

| 系統 | 關鍵檔案 |
|------|---------|
| 親密度任務派發 | MainGame\Manager\FavorManager.cs（5分鐘/60%機率/唯一任務位）|
| 索取任務 | MainGame\Favor\RequestMission.cs（權重抽物、5分鐘時限、日上限3）|
| 訂單任務 | MainGame\Favor\OrderMission.cs（Lv3+、日上限2、4/6/8hr+8hr領取窗）|
| 任務基底/計時 | MainGame\Favor\FavorMission.cs |
| 離線收益 | MainGame\OfflineEarnings.cs（純本地時間差、與員工無關）|
| 員工/摸魚 | MainGame\Role\Staff.cs、MainGame\Manager\StaffManager.cs（派工只看IsBusy）|
| 好友/社交 API | GSWebRequest\Friend.cs（SendHelp/SendFlower/GetLobbyInfo，次數server權威）|
| 好友資料 | Data\FriendData.cs（日上限、Perk加成）|
| 拜訪好友家 | UILayer\VisitLayer\VisitLayer.cs（米克生成、CanPlayGame判斷順序）|
| 好友互動列表 | UILayer\Friend\Interact\FriendInteract*.cs（文案key吃表、type對應寫死）|
| 時光交易師 | MainGame\Manager\TimeTraderManager.cs、Data\TimeTraderData.cs、MainGame\TimeTrader\TimeTraderScrollingMarquee.cs |
| 存檔/同步 | SaveManager.cs（10分鐘AutoSave上傳）、水族館編輯 dirty 見 MainGame\Manager\AquariumManager.cs |
| 菜單/可製作 | Data\OrderMenuData.cs（GetCraftableList = 未鎖定）|
| 兌換數量 dialog | Dialogs\ScoreExchange\ScoreExchangeQuantitySelect.cs |

## 已知架構常識（設計時直接引用，出處已驗證過）

- **弱聯網**：好友看到的是「最後上傳的快照」；接收方效果一律進場結算，無即時推送。
- **次數/重置 server 權威**：前端不自己扣次數，打 API 後用回傳值刷新。
- **唯一任務位**：親密度任務同時只有一個 CurrentMission；訂單另有獨立 CurrentOrderMission 槽。
- **新增好友互動類型要動 code**（enum + switch case），文案本身吃多語系表。
