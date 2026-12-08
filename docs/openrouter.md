# OpenRouter 產圖設定

本 skill 透過 **OpenRouter Image API** 產出 16:9 YouTube 封面，預設模型為 `google/gemini-3.1-flash-lite-image`（Nano Banana 2 Lite）。所有對 OpenRouter 的請求經由 `PROXY_URL` 轉發，以避開地區限制。

## 1. 填入 API Key

```bash
copy .env.example .env
```

編輯 `.env` 填入金鑰；如需代理，另行填入自己的 `PROXY_URL`：

```env
OPENROUTER_API_KEY=sk-or-v1-你的金鑰
```

金鑰來源：[OpenRouter Keys](https://openrouter.ai/keys)

**禁止**把 `.env`、API key、proxy 密碼寫進 `SKILL.md` 或 commit。

## 2. 環境變數一覽

| 變數 | 必填 | 預設 | 說明 |
|------|------|------|------|
| `OPENROUTER_API_KEY` | 是 | （空） | Bearer token |
| `PROXY_URL` | 建議 | （空） | 自行填寫 HTTP/HTTPS proxy |
| `OPENROUTER_IMAGE_MODEL` | 否 | `google/gemini-3.1-flash-lite-image` | 產圖模型 slug |
| `OPENROUTER_IMAGE_API_URL` | 否 | `https://openrouter.ai/api/v1/images` | 專用 Image API |
| `OPENROUTER_API_URL` | 否 | `https://openrouter.ai/api/v1/chat/completions` | 僅非專用產圖時用 |
| `OPENROUTER_ASPECT_RATIO` | 否 | `16:9` | YouTube 封面比例 |
| `OPENROUTER_RESOLUTION` | 否 | `1K` | 解析度階層（Lite 以 1K 為主） |

## 3. API 呼叫方式

### Endpoint

```http
POST https://openrouter.ai/api/v1/images
Authorization: Bearer <OPENROUTER_API_KEY>
Content-Type: application/json
```

請求必須走 `PROXY_URL`（例如 Python `requests` 的 `proxies`、curl 的 `-x`）。

### 最小請求（文字生圖）

```json
{
  "model": "google/gemini-3.1-flash-lite-image",
  "prompt": "（依 SKILL.md 組好的封面提示詞）",
  "aspect_ratio": "16:9",
  "resolution": "1K",
  "n": 1
}
```

### 可選：使用者指定參考圖

預設自由設計角色，不傳入參考圖。只有使用者要求時才用 input_references 傳入其指定圖片：

```json
{
  "model": "google/gemini-3.1-flash-lite-image",
  "prompt": "Use the user-requested reference traits. Soft flat 2D cartoon illustration. MAIN TITLE ONLY. ...",
  "aspect_ratio": "16:9",
  "resolution": "1K",
  "n": 1,
  "input_references": [
    {
      "type": "image_url",
      "image_url": {
        "url": "data:image/png;base64,..."
      }
    }
  ]
}
```

預設不附加舊版角色及風格示例圖片。

### 成功回應

```json
{
  "created": 1748372400,
  "data": [
    {
      "b64_json": "<base64>",
      "media_type": "image/png"
    }
  ],
  "usage": {
    "prompt_tokens": 0,
    "completion_tokens": 4175,
    "total_tokens": 4175,
    "cost": 0.04
  }
}
```

將 `data[0].b64_json` 解碼存成 PNG 即可。

## 4. curl 煙霧測試

PowerShell（先載入 `.env` 或手動設變數）：

```powershell
$env:OPENROUTER_API_KEY = "sk-or-v1-..."
$env:PROXY_URL = "<YOUR_PROXY_URL>"

curl.exe -x $env:PROXY_URL `
  -X POST "https://openrouter.ai/api/v1/images" `
  -H "Authorization: Bearer $env:OPENROUTER_API_KEY" `
  -H "Content-Type: application/json" `
  -d "{\"model\":\"google/gemini-3.1-flash-lite-image\",\"prompt\":\"simple flat test icon, solid blue circle\",\"aspect_ratio\":\"16:9\",\"resolution\":\"1K\",\"n\":1}"
```

若回傳 JSON 內有 `b64_json`，代表連線與金鑰正常。

## 5. 與本 Skill 的對應

1. 依 `SKILL.md` 選動作、風格、一組主標題（預設無副標）→ 組出英文／中文混合提示詞
2. 指定原創角色、扁平柔和卡通風與 MAIN TITLE ONLY；只有使用者要求時才附參考圖
3. `POST` 到 Image API，`aspect_ratio=16:9`
4. 存檔並向使用者說明動作／風格選擇理由

官方文件：

- [Image Generation](https://openrouter.ai/docs/guides/overview/multimodal/image-generation)
- [模型頁：gemini-3.1-flash-lite-image](https://openrouter.ai/google/gemini-3.1-flash-lite-image)
