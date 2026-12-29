---
name: neko-kit-setup
description: 安裝、更新、健檢「貓咖工作包」。使用者說「安裝工作包」「工作包更新」「starter 升級」「工作包健檢」，或貼上工作包 README 的安裝段落時一律使用。原則：只加不刪，使用者自己的東西不碰，衝突列出來讓本人選。
---

# neko-kit-setup：工作包安裝／更新／健檢

## 名詞

- **工作包資料夾**：Windows `%USERPROFILE%\neko-starter-kit`；Mac `~/neko-starter-kit`。以下簡稱 KIT。
- **skills 資料夾**：`~/.claude/skills`（Windows 是 `%USERPROFILE%\.claude\skills`）。
- **共用規範區塊**：`~/.claude/CLAUDE.md` 裡 `<!-- neko-kit:start` 到 `<!-- neko-kit:end -->` 那段，內容來自 KIT 的 `CLAUDE.starter.md`。
- **路徑設定檔**：`~/.claude/neko-kit.local.md`，每人自己的，不進倉庫。
- **備份資料夾**：`~/.claude/neko-kit-backup/<日期>/`。

KIT 的 skill 清單 = `KIT/skills/` 底下每個資料夾（以當下實際列出的為準，不要背）。

## 鐵則

1. 只加不刪：不刪使用者任何 skill、不改共用規範區塊以外的 CLAUDE.md 內容。
2. 要動已存在的東西（同名 skill、舊區塊）之前，先複製到備份資料夾。
3. 同名但內容不同的 skill → 不自己決定，列出來讓使用者三選一：「改用工作包版／保留我的／工作包版為底、搬我的客製進去（搬好走回報流程給維護人）」。
4. 中文路徑不要用 PowerShell 處理；用 Bash 或內建工具。（接捷徑、搬備份的路徑都是純英文，可以用 PowerShell。）
5. 每一步做完就驗證（捷徑存在且指向 KIT、檔案讀得到），失敗兩次就換方法並告訴使用者。
6. 絕不用 `Remove-Item -Recurse` 或 `rm -rf` 處理捷徑或舊 skill 資料夾——對捷徑這樣做可能連工作包本體一起刪。要移走一律用搬移到備份資料夾。

## 流程 A：安裝

1. **前置檢查**：`git --version` 有；KIT 已 clone（沒有就照 README 先 clone；倉庫是公開的，clone 失敗多半是網路或 git 沒裝，請使用者照 README 排查，不要重試第三次）。
2. **開場健檢**（只看不動），列一張表給使用者：
   - KIT 每支 skill：skills 資料夾裡「沒有／已是工作包捷徑／有同名的一般資料夾」。
   - `~/.claude/CLAUDE.md`：存不存在、有沒有共用規範區塊。
3. **接捷徑**（只處理「沒有」的）：
   - Windows（PowerShell，免管理員）：
     `New-Item -ItemType Junction -Path "$env:USERPROFILE\.claude\skills\<名稱>" -Target "$env:USERPROFILE\neko-starter-kit\skills\<名稱>"`
   - Mac：`ln -s ~/neko-starter-kit/skills/<名稱> ~/.claude/skills/<名稱>`
   - 驗證：讀得到 `~/.claude/skills/<名稱>/SKILL.md`。
4. **同名衝突**：先比內容。完全一樣 → 把舊資料夾整個搬進備份資料夾（Windows：`Move-Item "$env:USERPROFILE\.claude\skills\<名稱>" "$env:USERPROFILE\.claude\neko-kit-backup\<日期>\<名稱>"`；Mac：`mv`），確認原位置已空再接捷徑；不一樣 → 照鐵則 3 列出差異重點讓使用者選，選「改用工作包版」也是同樣搬移後接捷徑。
5. **共用規範區塊**：
   - CLAUDE.md 不存在 → 建立，內容就是 `CLAUDE.starter.md`。
   - 存在但沒有區塊 → 備份，把 `CLAUDE.starter.md` 整段加到檔尾。
   - 已有區塊 → 備份，只把兩個標記之間換成新版。
   - 區塊外若有跟區塊衝突的規則，列出來讓使用者決定，不自己刪。
6. **路徑設定檔**：若 `~/.claude/neko-kit.local.md` 不存在，複製 `KIT/templates/neko-kit.local.example.md` 過去，先問使用者：「部門有整理好的內部網址清單嗎？有的話整段貼給我。」
   - **有貼**：照範本每一列的名稱，從貼上的內容對應填入；對不到的列、以及本機路徑，再逐項問（一次問一項）。填完把整張表給使用者看一次確認。
   - **沒有**：照範本的表（本機路徑、內部網址、需求表）每一列逐項問（一次問一項，可回答「沒有」；範本有幾列就問幾列，不要背）。
   - 兩種方式都一樣：網址只存在這個本機檔，絕不寫進工作包資料夾；本機路徑填完確認存在。
   - **上傳表記錄資料夾**例外：使用者回答「沒有」或資料夾不存在 → 直接幫他在桌面新增 `commit表格記錄`（Windows：`%USERPROFILE%\Desktop\commit表格記錄`；Mac 沒有遊戲 code，跳過），建好確認存在，路徑寫進設定檔，結算表註明「已新增」。使用者指定了別的位置但那裡沒有 → 先問要不要在那裡建，不要自己改到桌面。
7. **結算表**：裝了哪些、跳過哪些（原因）、哪些等使用者選、備份放哪。提醒重開 Claude Code。

## 流程 B：更新（「工作包更新」）

1. 記下目前版本：`git -C KIT rev-parse --short HEAD`。
2. `git -C KIT pull`。失敗（認證、衝突）就停下來說原因，不要硬改 KIT 裡的檔案。
3. 用 `git -C KIT log --oneline <舊版>..HEAD` 和 `CHANGELOG.md` 摘要這次改了什麼，三到五行人話。
4. 既有捷徑不用動（已自動是新版）。新增的 skill → 走流程 A 第 3、4 步。KIT 刪掉的 skill → 捷徑會斷，列出來問使用者要不要移除捷徑。
5. 共用規範區塊 → 走流程 A 第 5 步（只換標記之間）。
6. 範本 `templates/neko-kit.local.example.md` 若多了新項目，問使用者補填（「上傳表記錄資料夾」沒有就照流程 A 第 6 步幫他在桌面新增）。
7. 結算表＋提醒重開。

## 流程 C：健檢（「工作包健檢」）

只看不動，列出：
- 斷掉的捷徑、指到別處的捷徑。
- 同名或功能重疊的 skill（比對 description 的觸發詞）。
- CLAUDE.md：區塊是否在、是否比 KIT 舊、區塊外有沒有跟它衝突或重複的規則、整份是否過長（超過 300 行提醒）。
- 路徑設定檔裡已經不存在的路徑。
每項給建議，使用者選了才動，動之前備份。
