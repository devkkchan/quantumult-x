# quantumult-x

Self-maintained Quantumult X remote rule sets for an overseas (inbound / 回国) setup.
No third-party rule sets are used. Every domain here was added on purpose.

## Files

| File | Policy in Quantumult X | What goes in it |
| --- | --- | --- |
| `rules/Direct.list` | `direct` | Residence-country local services, Apple, Microsoft |
| `rules/Reject.list` | `reject` | Ad / tracking domains |
| `rules/China.list` | `China` | Mainland services geo-blocked or degraded abroad (Bilibili, iQiyi, Youku, Tencent Video, NetEase Cloud Music, Mango TV, CCTV, Weibo, Zhihu, Xiaohongshu...) |
| `rules/AI.list` | `AI` | OpenAI, Claude, Gemini (HOST rules only), Copilot, Perplexity, Grok, etc. |

Telegram, WhatsApp, TikTok, Netflix, Disney+ and X are intentionally
**not** listed anywhere: they fall through to the profile's last rule,
`final, direct`.

YouTube and Spotify are intentionally **not** listed yet.

## Rule format

One rule per line, no policy in the `.list` files — the profile's
`force-policy` decides where a whole list goes:

```
HOST-SUFFIX, example.com
HOST, api.example.com
IP-CIDR, 1.2.3.0/24, no-resolve
```

- Prefer `HOST-SUFFIX` for a whole service, `HOST` when only one
  subdomain should move (e.g. `v.qq.com`, `music.163.com`,
  `gemini.google.com` — never pull all of `qq.com` / `google.com` in).
- A domain suffix may live in **only one** list. First match wins in
  Quantumult X, and the profile order is: Direct, Reject, AI, China.

## Setup

1. Create a public GitHub repo named `quantumult-x` and push this folder.
2. `inbound.conf` already points at `devkkchan` (4 URLs). Fill
   in your subscription in `[server_remote]`. Never commit a real
   subscription URL — keep the committed copy as a placeholder.
3. Import `inbound.conf` in Quantumult X (download from your repo's raw
   URL, or import the local file after filling in your subscription).

Rules update in the app every 86400s, or force-update from the app.

## Maintenance

- Missed a domain? Check the app's activity log, add one line to the
  right list, commit. Git history is the changelog and the rollback.
- Site broke after a Reject change? Comment the line out with `#` first.
- `scripts/validate.py` (also run by GitHub Actions on every push)
  checks line format and cross-list duplicates:

```
python3 scripts/validate.py
```
