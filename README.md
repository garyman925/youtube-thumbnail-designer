# YouTube Thumbnail Designer

Cursor Agent Skill：教學頻道 YouTube 封面設計，並經 **OpenRouter Image API** 產圖。

**Version：** 1.4

## 用途

輸入教學主題後，自動產出：

- 一組超大主標題（預設不加副標橫幅）
- 主題小彩蛋／塗鴉構想
- 預設風格擇一（對齊 `template-style.png` 六種）
- 透過 OpenRouter（`google/gemini-3.1-flash-lite-image`）生成 16:9 封面

## 安裝（Cursor）

把本資料夾放到：

- 個人技能：`~/.cursor/skills/youtube-thumbnail-designer/`
- 或專案技能：`.cursor/skills/youtube-thumbnail-designer/`

核心檔案為 `SKILL.md`。參考資產：

- `character-sample.png` — Character Anchor（唯一角色）
- `template-style.png` — 構圖／風格參考（忽略圖中人物）

## OpenRouter 產圖設定

1. 複製環境檔並填入金鑰：

```bash
copy .env.example .env
```

2. 在 `.env` 填入 `OPENROUTER_API_KEY=`（其餘已預填 proxy 與模型）。

3. 完整說明見 [docs/openrouter.md](docs/openrouter.md)。

預設：

| 項目 | 值 |
|------|-----|
| Model | `google/gemini-3.1-flash-lite-image` |
| Image API | `https://openrouter.ai/api/v1/images` |
| Proxy | `http://tyapi.ilearner.space:12545` |
| Aspect | `16:9` |

煙霧測試：

```bash
python scripts/gen_thumbnail.py --prompt "flat blue circle icon test" --out output/test.png
```

正式產圖（帶角色錨點）：

```bash
python scripts/gen_thumbnail.py \
  --prompt "<完整封面提示詞>" \
  --out output/thumbnail.png \
  --ref character-sample.png
```

依賴：`pip install requests`

## 角色錨點摘要

- 唯一來源：`character-sample.png` 卡通博士
- ★ 100% 原用外型；禁止改臉／換衣／加眼鏡／改成 3D
- 姿勢與道具可依主題新創，外型特徵不可變
- 2D 扁平向量貼紙風 + 白色粗描邊
- 【左人右字】半身大特寫，角色佔畫面左側約 35%～45% 寬度

## Changelog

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
