#!/usr/bin/env python3
"""Generate a YouTube thumbnail via OpenRouter Image API.

Usage:
    python scripts/gen_thumbnail.py --prompt "..." --out output/thumb.png
    python scripts/gen_thumbnail.py --prompt "..." --out output/thumb.png --ref user-reference.png

Loads .env from the skill root (or CWD). Never commit API keys.
"""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import sys
from pathlib import Path

try:
    import requests
except ImportError:
    print("Missing dependency: pip install requests", file=sys.stderr)
    sys.exit(1)


ROOT = Path(__file__).resolve().parent.parent


def load_dotenv(path: Path) -> None:
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def file_to_data_url(path: Path) -> str:
    mime, _ = mimetypes.guess_type(path.name)
    if not mime:
        mime = "image/png"
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def main() -> int:
    load_dotenv(ROOT / ".env")
    load_dotenv(Path.cwd() / ".env")

    parser = argparse.ArgumentParser(description="OpenRouter thumbnail generator")
    parser.add_argument("--prompt", required=True, help="Image generation prompt")
    parser.add_argument("--out", required=True, help="Output image path (.png)")
    parser.add_argument(
        "--model",
        default=os.environ.get(
            "OPENROUTER_IMAGE_MODEL", "google/gemini-3.1-flash-lite-image"
        ),
    )
    parser.add_argument(
        "--aspect-ratio",
        default=os.environ.get("OPENROUTER_ASPECT_RATIO", "16:9"),
    )
    parser.add_argument(
        "--resolution",
        default=os.environ.get("OPENROUTER_RESOLUTION", "1K"),
    )
    parser.add_argument(
        "--ref",
        action="append",
        default=[],
        help="Optional user-requested reference image path (repeatable). Omit for original characters",
    )
    args = parser.parse_args()

    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        print(
            "OPENROUTER_API_KEY is empty. Copy .env.example to .env and fill the key.",
            file=sys.stderr,
        )
        return 1

    url = os.environ.get(
        "OPENROUTER_IMAGE_API_URL", "https://openrouter.ai/api/v1/images"
    ).strip()
    proxy = os.environ.get("PROXY_URL", "").strip()
    proxies = {"http": proxy, "https": proxy} if proxy else None

    payload: dict = {
        "model": args.model,
        "prompt": args.prompt,
        "aspect_ratio": args.aspect_ratio,
        "resolution": args.resolution,
        "n": 1,
    }

    refs = []
    for ref in args.ref:
        p = Path(ref)
        if not p.is_file():
            p = ROOT / ref
        if not p.is_file():
            print(f"Reference not found: {ref}", file=sys.stderr)
            return 1
        refs.append(
            {
                "type": "image_url",
                "image_url": {"url": file_to_data_url(p)},
            }
        )
    if refs:
        payload["input_references"] = refs

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/skills/youtube-thumbnail-designer",
        "X-Title": "youtube-thumbnail-designer",
    }

    try:
        resp = requests.post(
            url, headers=headers, json=payload, proxies=proxies, timeout=180
        )
    except requests.RequestException as exc:
        print(f"Request failed: {exc}", file=sys.stderr)
        return 1

    if resp.status_code >= 400:
        print(f"HTTP {resp.status_code}: {resp.text[:2000]}", file=sys.stderr)
        return 1

    try:
        data = resp.json()
    except json.JSONDecodeError:
        print(f"Non-JSON response: {resp.text[:2000]}", file=sys.stderr)
        return 1

    items = data.get("data") or []
    if not items or not items[0].get("b64_json"):
        print(f"Unexpected response: {json.dumps(data)[:2000]}", file=sys.stderr)
        return 1

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(base64.b64decode(items[0]["b64_json"]))
    print(f"Saved: {out.resolve()}")
    if "usage" in data:
        print(f"usage: {json.dumps(data['usage'], ensure_ascii=False)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
