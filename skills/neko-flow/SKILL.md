---
name: neko-flow
description: >-
  產出或審查「貓咪造咖（Neko Café）」的 drawio 流程圖。當 PM 說「幫我產／畫 XX 的流程圖」
  「這段怎麼寫流程圖」「我流程圖這樣寫對嗎」「幫我看這張流程圖會不會卡住／有沒有漏」「給我
  drawio 編輯檔」，或企劃討論中一段規則定案、需要視覺化給工程師看時，一律使用這個 skill。
  輸出為可直接用 diagrams.net／draw.io 開啟編輯的 .drawio XML 檔，自動套用部門繪圖慣例
  （判斷用菱形、是=🟢 往下、否=紅❌ 往右）。若目的是寫企劃文件本體用 neko-prd；
  若要查遊戲現在怎麼運作，先套 neko-code 的查證規則再回來畫圖。
---

# neko-flow：貓咪造咖流程圖產生與審查

幫 PM 把「文字規則」變成「工程師可以直接照做的 drawio 流程圖」，或反過來幫使用者檢查
既有流程圖的邏輯漏洞。省掉每次重新交代繪圖慣例、產出壞檔打不開、邏輯卡死被工程師
退回的三種重複成本。

## 兩種模式（先判斷是哪種）

- **產生模式**：PM 給一段規則描述（口述、企劃節錄、討論結論）→ 產出 .drawio 檔。
- **審查模式**：PM 給一張既有流程圖（.drawio / .xml 路徑）→ 回報邏輯問題清單。
  使用者問「這樣寫對嗎」「會不會變成一直等」都是審查模式。

## 開始前：確認範圍（已講清楚的別重問）

1. **系統／機制名稱**與這張圖的邊界（一張圖一個機制；跨機制先拆張）。
2. **規則來源**：PM 口述？企劃檔？還是要對照遊戲現況？
   涉及「遊戲目前怎麼做」的分支，套用 neko-code 的規則查 code 佐證，不憑印象畫。
3. **輸出位置**：預設存到現行版本資料夾（如 `%USERPROFILE%\Desktop\catcafe\v1.XX○○系統\`），
   檔名慣例 `○○系統流程圖.drawio.xml`（對齊 catcafe 資料夾既有檔案的雙副檔名；
   同名檔已存在時另存 `_v2`，不覆蓋）。
   PM 說「直接寫在這裡給我就好」時，改在對話中用縮排文字版呈現流程，不落檔。

## 部門繪圖慣例（鐵則，每張圖都要遵守）

這些是 PM 明確交代過的規則，不用再問、不准走樣：

1. **判斷節點用菱形**，內文寫成問句（例：「架上有花束？」）。
2. **分支標籤不用文字「是／否」**：是＝`🟢`、否＝紅色`❌`（edge label）。
3. **方向**：「是」往下畫；「否」先往右畫，之後的延續流程再往下。
   一般（非判斷）流程一律往下。
4. **這張圖是給工程師看的**：每個節點都要可實作——定時觸發要標「每 X 秒觸發」，
   機率要標數字，狀態變化要寫清楚主詞（誰、對什麼、做什麼）。
5. **持續判定 vs 單次判定要畫出差別**：會反覆輪詢的判斷，要有迴圈邊回到判斷點
   （並標觸發間隔），不能畫成判一次就死等玩家操作。
6. 一個區塊一個粗體標題節點（例：**顧客進店流程**），多個子流程放同一頁時用標題分區。

## drawio XML 規格模板（直接抄，只改文字與座標）

外框：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net">
  <diagram name="第 1 頁" id="flow-01">
    <mxGraphModel dx="1400" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="827" pageHeight="1169" math="0" shadow="0">
      <root>
        <mxCell id="0" /><mxCell id="1" parent="0" />
        <!-- 節點與邊放這裡 -->
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

節點樣式（對齊 PM 現有檔案的用色）：

| 用途 | style |
|---|---|
| 區塊標題 | `text;html=1;fontSize=14;fontStyle=1;align=left;` |
| 一般流程（矩形） | `rounded=1;whiteSpace=wrap;html=1;fillColor=#E8E8E8;strokeColor=#888888;fontSize=12;fontColor=#333333;` |
| 判斷（菱形） | `rhombus;whiteSpace=wrap;html=1;fillColor=#fff2cc;strokeColor=#d6b656;fontSize=12;` |
| 定時觸發入口 | 一般流程樣式，文字寫「每 X 秒觸發」 |

邊（連線）：`edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;endArrow=classic;`

分支標籤（掛在邊上的子 cell）：

```xml
<mxCell id="eYES" edge="1" parent="1" source="判斷id" target="是的下一步id"
  style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=classic;exitX=0.5;exitY=1;">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
<mxCell id="eYESlabel" connectable="0" parent="eYES" vertex="1"
  style="edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];fontSize=11;"
  value="🟢">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
<mxCell id="eNO" edge="1" parent="1" source="判斷id" target="否的下一步id"
  style="edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=classic;exitX=1;exitY=0.5;">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
<mxCell id="eNOlabel" connectable="0" parent="eNO" vertex="1"
  style="edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];fontSize=11;"
  value="&lt;span style=&quot;color: rgb(255, 0, 0);&quot;&gt;❌&lt;/span&gt;">
  <mxGeometry relative="1" as="geometry" />
</mxCell>
```

排版基準：節點寬 160–260、高 55–65；垂直間距 ≥60、水平間距 ≥100；
「是」出口 `exitX=0.5;exitY=1`（下緣），「否」出口 `exitX=1;exitY=0.5`（右緣）。
樣式細節拿不準時，讀 `%USERPROFILE%\Desktop\catcafe\v1.21花園系統\顧客消費系統流程圖.drawio.xml`
對照（路徑先驗證存在，該檔是 PM 手上的標準範本）。

## XML 安全與驗證（過去真的炸過，不可跳過）

1. **value 內的特殊字元一律跳脫**：`&`→`&amp;`、`<`→`&lt;`、`>`→`&gt;`、`"`→`&quot;`。
   曾因 `&` 未跳脫產出打不開的檔案。value 裡要換行用 `&lt;div&gt;…&lt;/div&gt;`。
2. **交付前自驗**（用 node，本機 python 是 Windows Store 空殼不可用；node 沒有內建
   DOMParser，直接跑下面這段檢查腳本，把 `檔案路徑` 換掉即可）：

   ```bash
   node -e "
   const fs=require('fs');
   const xml=fs.readFileSync(process.argv[1],'utf8');
   const opens=(xml.match(/<mxCell/g)||[]).length;
   const closes=(xml.match(/<\/mxCell>/g)||[]).length+(xml.match(/<mxCell[^>]*\/>/g)||[]).length;
   console.log('mxCell 開閉:', opens===closes?'OK':'MISMATCH '+opens+'/'+closes);
   const bare=xml.match(/&(?!amp;|lt;|gt;|quot;|apos;|#)/g);
   console.log('裸 &:', bare?('FAIL x'+bare.length):'OK');
   const ids=new Set([...xml.matchAll(/<mxCell id=\"([^\"]+)\"/g)].map(m=>m[1]));
   let bad=0;
   for(const e of xml.matchAll(/<mxCell[^>]*edge=\"1\"[^>]*>/g)){
     for(const k of ['source','target']){
       const m=new RegExp(k+'=\"([^\"]+)\"').exec(e[0]);
       if(m&&!ids.has(m[1])){console.log('缺 '+k+':',m[1]);bad++}
     }
   }
   console.log('edge id 對應:', bad?'FAIL':'OK');
   " "檔案路徑"
   ```

   三項都 OK 才算過；另人工確認每個菱形都有恰好一條 🟢 邊與一條 ❌ 邊
   （多分支判斷除外，需 PM 同意）。
3. 驗證過了才交付；驗證失敗就修，不准把壞檔給 PM。

## 審查模式檢查清單

讀圖後逐項檢查，回報格式：問題清單（位置＝節點文字、問題、建議修法），沒問題的面向明說。

- **死等**：判斷「否」之後沒有回到輪詢，變成永遠等玩家手動操作（補花機制曾踩過）。
- **無限迴圈**：迴圈沒有出口條件或出口條件永不成立。
- **缺分支**：菱形只有一條出邊；或列舉型判斷少了狀態。
- **同時觸發衝突**：兩個定時器可能同 tick 搶同一資源，圖上沒定先後。
- **主詞不明**：節點看不出是 client、server 還是玩家操作；server 權威的判斷
  （次數、重置、好友互動）標成 client 端。
- **慣例走樣**：否沒用紅❌、是沒往下、判斷不是菱形——一併指出。

## 複雜度與 subagent 委派判斷

- **≤25 個節點**（一般單機制流程圖）：主對話直接做，不派工。
- **要對照遊戲 code 才能畫的分支**：按 neko-code 規則派 Explore（haiku）定點查證，
  拿到 `檔案:行號` 佐證再畫；查不到就在節點標「規則待工程確認」，不要編。
- **>25 節點或跨多機制**：先在對話裡列「節點清單＋分支表」給 PM 確認，確認後
  才生成 XML；生成仍在主對話做（XML 是機械工作，拆段寫入即可）。
- **審查 >100KB 的既有 .drawio**：派 general-purpose（sonnet）subagent 讀檔並萃取
  「節點＋邊」結構表回來，主對話只對結構表做邏輯檢查。
- **產出後驗收**：檔案落地後，另派 fresh-context subagent（sonnet）開檔核對：
  打得開、慣例六條全過、edge id 全對得上（驗證不自驗：另開 subagent 驗）。

## 交付格式

1. 檔案路徑（可點）。
2. 用 3–6 行文字說明這張圖的分區與主迴圈，讓 PM 不用開檔也知道畫了什麼。
3. 列出你自行做的取捨（例：某判斷改成持續輪詢、某規則圖上標了待確認）≤5 條。
4. 有「規則待工程確認」節點時，逐條列出讓 PM 帶去問工程師。
