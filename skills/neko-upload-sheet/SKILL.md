---
name: neko-upload-sheet
description: 「貓咪造咖」總表改完要放進 Unity 時使用。使用者說「上傳表」「傳表」「上傳 XX 表」「把總表放進 Unity」「commit 表」，或丟一個「CatCafe - 表名.csv」說要上傳時一律使用。流程：commit表格記錄\今天日期 裡的 csv → 檔名去掉 (1) → 取代最新版 C:\CatCafe<版本號>\Assets\Editor\CSV 的同名檔 → 移到［已傳］。沒有同名檔就只回報、不放進去。SVN commit 由使用者自己做。
---

# 上傳表（總表 csv → Unity）

總表改完後，要把那張表的 csv 放進遊戲專案，才能 commit。腳本：這個資料夾裡的 `upload_sheet.py`，照著跑，不要手動一個個搬。

## 使用者自己先做的事

1. 在總表（Google 試算表）打開改過的那張表 → 檔案 → 下載 → 逗號分隔值（.csv）。
2. 下載的檔名會是 `CatCafe - 表名.csv`（例：`CatCafe - Bouquet.csv`）。
3. 把檔案放進記錄資料夾裡「今天日期」的資料夾，例：12/7 → `commit表格記錄\1207`。桌面還沒有這些資料夾的話，先說「上傳表」，Claude 會幫你建好再放。
   - 記錄資料夾預設在 `%USERPROFILE%\Desktop\commit表格記錄`；放在別處的，寫進 `~/.claude/neko-kit.local.md` 的「上傳表記錄資料夾」。
4. 跟 Claude 說「上傳表」。

## 流程（腳本會做）

1. **日期資料夾**：桌面還沒有 `commit表格記錄` 就先新增（`--base` 指定別處時，那裡沒有就停下來問，不自己建）；裡面的 `<今天 MMDD>` 沒有就建立；再裡面要有 `已傳` 資料夾，沒有也建立。
2. **找遊戲資料夾**：`C:\CatCafe<數字>` 取數字最大、而且有 `Assets\Editor\CSV` 的（CatCafe1260 → 1270 → 2000 都會自動換），判定法跟 neko-code 一樣。
3. **檔名**：只處理日期資料夾第一層的 `.csv`。檔名一定要是 `CatCafe - 表名.csv`；`CatCafe - Bouquet(1).csv`、`CatCafe - Bouquet (2).csv` 會先改回 `CatCafe - Bouquet.csv` 再繼續。改回去時資料夾裡已經有同名檔 → 不動，回報請使用者決定留哪個。檔名不是「CatCafe - 」開頭的不處理，直接回報。
4. **兩種情況**：
   - 遊戲 CSV 資料夾**有**同名檔 → 直接取代，複製後比對內容一致，再把檔移到 `已傳`（已傳裡有同名舊檔會覆蓋）。
   - **沒有**同名檔 → 不放進去、不移動、不做其他動作，只跟使用者說「這邊沒有相同的檔案」。
5. 流程到這裡結束。**SVN commit 使用者自己做，不要碰 SVN。**

## 怎麼跑

```
python -I ~/.claude/skills/neko-upload-sheet/upload_sheet.py --dry-run     # 先試跑看會動哪些檔
python -I ~/.claude/skills/neko-upload-sheet/upload_sheet.py               # 真的跑
```
- 不是今天的資料夾：加 `--date 1207`。
- 記錄資料夾不在預設位置：加 `--base "<neko-kit.local.md 寫的路徑>"`。
- 使用者說「上傳表」就直接跑，跑完照腳本輸出回報：取代了哪幾張、哪些沒有同名檔、哪些檔名不對。
- 使用者給的 csv 不在日期資料夾（例如在「下載」）→ 先問要不要搬進今天的日期資料夾，不要自己搬。
- 日期資料夾裡沒有 csv → 腳本會說「沒有要上傳的」，請使用者先下載放進去。

## 注意

- 遊戲資料夾平常只能讀；**唯一例外**就是這個流程：只取代 `Assets\Editor\CSV` 裡已經存在的同名 csv，不新增、不刪、不碰 `.meta` 和其他檔。
- 這張表如果是 Claude 剛改過的，上傳前先確認總表格式（共用規範「填表一定對照前後格式」）。
- 遊戲資料夾判定只認 Windows 的 `C:\CatCafe<數字>`；Mac 沒有遊戲 code，不能用這支。
