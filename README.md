# YouTube Thumbnail Designer

Cursor Agent Skill：教學頻道 YouTube 封面設計，並經 **OpenRouter Image API** 產圖。

**Version：** 1.5

## 用途

輸入教學主題後，自動產出：

- 一組超大主標題（預設不加副標橫幅）
- 主題小彩蛋／塗鴉構想
- 按主題自由設計原創角色，採用扁平柔和卡通風
- 透過 OpenRouter（`google/gemini-3.1-flash-lite-image`）生成 16:9 封面

## 安裝（Cursor）

把本資料夾放到：

- 個人技能：`~/.cursor/skills/youtube-thumbnail-designer/`
- 或專案技能：`.cursor/skills/youtube-thumbnail-designer/`

核心檔案為 `SKILL.md`。參考資產：

- `character-sample.png` — 舊版博士示例，預設不使用
- `template-style.png` — 舊版構圖示例，非新版風格標準，預設不使用

## OpenRouter 產圖設定

1. 複製環境檔並填入金鑰：

```bash
copy .env.example .env
```

2. 在 `.env` 填入 `OPENROUTER_API_KEY=`；如需代理，另行填入自己的 `PROXY_URL`。

3. 完整說明見 [docs/openrouter.md](docs/openrouter.md)。

預設：

| 項目 | 值 |
|------|-----|
| Model | `google/gemini-3.1-flash-lite-image` |
| Image API | `https://openrouter.ai/api/v1/images` |
| Proxy | 未設定；按需要自行填寫 `PROXY_URL` |
| Aspect | `16:9` |

煙霧測試：

```bash
python scripts/gen_thumbnail.py --prompt "flat blue circle icon test" --out output/test.png
```

正式產圖（自由設計角色）：

```bash
python scripts/gen_thumbnail.py \
  --prompt "<完整封面提示詞>" \
  --out output/thumbnail.png
```

依賴：`pip install requests`

## 角色與風格
- 按主題自由設計原創卡通人物、動物或擬人化角色，不固定使用博士。
- 2D 扁平柔和卡通風：圓潤造型、柔和配色、簡潔線條及輕微陰影。
- 左角色右文字，半身大特寫，角色佔寬度約 35%～45%。
- 只有使用者要求時才附上指定參考圖。

## Changelog

### 1.5
- 改為自由設計原創角色及扁平柔和卡通風，取消預設角色參考圖。

以下為舊版歷史，不代表目前規則。

### 1.4
- 文字預設改為「只要主標題」；禁止自行加副標橫幅（如幼兒入門／適用對象）

### 1.3
- 接入 OpenRouter Image API（`google/gemini-3.1-flash-lite-image` + `PROXY_URL`）
- 新增 `.env.example`、`docs/openrouter.md`、`scripts/gen_thumbnail.py`

### 1.2
- Character Anchor 綁定 `character-sample.png`，強調 100% 原用與可創作新動作
- 風格庫對齊 `template-style.png` 六種；明確禁止沿用風格圖人物
- 補資產職責、副標選配、Workflow 角色鎖定檢查

### 1.1
- 新增 Core Rules：【尺寸與構圖硬性約束】（半身大特寫、左人右字、畫面佔比與邊界切齊）
