#!/usr/bin/env bash
# 倉庫是公開的：推之前掃機密、內部網址、Google/Notion 文件 ID、公司 email、個人路徑。用法：bash scripts/scan_secrets.sh   （有命中 → 結束碼 1，不要推）
cd "$(dirname "$0")/.." || exit 2
extra=()
# 公司網域等規則放在不上傳的 scripts/scan_patterns.local（一行一個正規式），只有維護人電腦有
[ -f scripts/scan_patterns.local ] && extra=(-f scripts/scan_patterns.local) || echo "（提醒：沒有 scripts/scan_patterns.local，公司網域沒掃）"
hits=$(git ls-files -co --exclude-standard | grep -v '^scripts/scan_secrets.sh$' | while IFS= read -r f; do
  grep -HnE \
    -e 'glpat-[A-Za-z0-9_-]{10,}' \
    -e 'ntn_[A-Za-z0-9]{20,}' -e 'secret_[A-Za-z0-9]{20,}' \
    -e 'ghp_[A-Za-z0-9]{20,}' -e 'github_pat_[A-Za-z0-9_]{20,}' \
    -e 'sk-[A-Za-z0-9_-]{20,}' -e 'AIza[0-9A-Za-z_-]{30,}' \
    -e 'xox[abpr]-[A-Za-z0-9-]{10,}' \
    -e '[Pp]assword *[:=]' -e '[Aa]uthorization: *(Bearer|Basic) [A-Za-z0-9]' \
    -e 'docs\.google\.com/(spreadsheets|document|presentation)/d/[A-Za-z0-9_-]{20,}' \
    -e 'script\.google\.com/[^ ]*/d/[A-Za-z0-9_-]{20,}' \
    -e 'notion\.(so|com)/[^ )]*[0-9a-f]{32}' -e '\b[0-9a-f]{32}\b' \
    -e '[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}' \
    -e 'C:\\Users\\[A-Za-z]+\\' -e '/Users/[a-z]+/' \
    "${extra[@]}" "$f" 2>/dev/null
done)
if [ -n "$hits" ]; then
  echo "⚠️ 發現疑似機密或個人路徑，先處理再推："
  echo "$hits"
  exit 1
fi
echo "✅ 沒掃到機密"
