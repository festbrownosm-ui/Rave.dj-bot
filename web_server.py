#!/usr/bin/env python3
"""
Built-in HTTP server hosting the Bot's Privacy Policy (`/privacy`), Terms of Service (`/terms`),
Legal Link Hub (`/`), and Cloud Health Check (`/health`).

Can be run standalone:
  python3 web_server.py
Or automatically inside `bot.py` when `PORT` or `WEB_SERVER_PORT` is set!
"""

from __future__ import annotations

import asyncio
import logging
import os
from pathlib import Path

from aiohttp import web

logger = logging.getLogger("ravedj.webserver")

ROOT_DIR = Path(__file__).resolve().parent
PRIVACY_HTML_PATH = ROOT_DIR / "privacy_policy.html"
TERMS_HTML_PATH = ROOT_DIR / "terms_of_service.html"

INDEX_HUB_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Rave.dj Discord Bot — Privacy Policy &amp; Terms Links</title>
  <style>
    :root {
      --bg: #0b0b14;
      --surface: #131426;
      --surface-alt: #1a1c35;
      --border: rgba(139, 92, 246, 0.28);
      --text: #eef0ff;
      --muted: #a5a9cc;
      --magenta: #ff2a85;
      --cyan: #00f0ff;
      --green: #10b981;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
      background:
        radial-gradient(circle at 15% 0%, rgba(255, 42, 133, 0.16), transparent 42%),
        radial-gradient(circle at 85% 10%, rgba(0, 240, 255, 0.14), transparent 42%),
        var(--bg);
      color: var(--text);
      line-height: 1.6;
      padding: 44px 20px 72px;
    }
    .container { max-width: 780px; margin: 0 auto; }
    .hero {
      background: linear-gradient(135deg, rgba(255, 42, 133, 0.16), rgba(139, 92, 246, 0.18));
      border: 1px solid var(--border);
      border-radius: 20px;
      padding: 34px 32px;
      margin-bottom: 24px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
    }
    .badge {
      display: inline-block;
      font-size: 0.76rem;
      font-weight: 700;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--cyan);
      background: rgba(0, 240, 255, 0.1);
      border: 1px solid rgba(0, 240, 255, 0.3);
      padding: 5px 12px;
      border-radius: 999px;
      margin-bottom: 12px;
    }
    h1 { margin: 0 0 8px; font-size: clamp(1.65rem, 3.4vw, 2.2rem); }
    p.sub { margin: 0; color: var(--muted); }
    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px 26px;
      margin-bottom: 18px;
    }
    .card h2 {
      margin: 0 0 6px;
      font-size: 1.18rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }
    .card p { margin: 0 0 14px; color: var(--muted); font-size: 0.94rem; }
    .url-row {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
    }
    input.url-box {
      flex: 1 1 280px;
      background: var(--surface-alt);
      border: 1px solid rgba(255, 255, 255, 0.12);
      color: var(--cyan);
      padding: 10px 14px;
      border-radius: 10px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 0.88rem;
    }
    button.btn, a.btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 10px 16px;
      border-radius: 10px;
      font-weight: 600;
      font-size: 0.9rem;
      cursor: pointer;
      text-decoration: none;
      border: none;
      transition: transform 0.12s ease, opacity 0.12s ease;
    }
    button.btn.copy {
      background: var(--magenta);
      color: #fff;
    }
    a.btn.open {
      background: rgba(0, 240, 255, 0.12);
      color: var(--cyan);
      border: 1px solid rgba(0, 240, 255, 0.32);
    }
    button.btn:hover, a.btn:hover { opacity: 0.92; transform: translateY(-1px); }
    footer { text-align: center; color: var(--muted); font-size: 0.84rem; margin-top: 28px; }
  </style>
</head>
<body>
  <div class="container">
    <div class="hero">
      <div class="badge">🎧 Discord Developer Portal Ready</div>
      <h1>Rave.dj Bot — Privacy &amp; Policy Links</h1>
      <p class="sub">Copy these URLs directly into your Discord Application's <strong>General Information</strong> settings.</p>
    </div>

    <div class="card">
      <h2>🔒 Privacy Policy URL</h2>
      <p>Covers transient in-memory processing, disabled <code>MESSAGE_CONTENT</code> intent, self-deafened voice streaming, and GDPR rights.</p>
      <div class="url-row">
        <input id="privacy-url" class="url-box" type="text" readonly value="/privacy" />
        <button class="btn copy" onclick="copyUrl('privacy-url', this)">Copy Link</button>
        <a class="btn open" href="/privacy">Open Page →</a>
      </div>
    </div>

    <div class="card">
      <h2>📜 Terms of Service URL</h2>
      <p>Covers acceptable slash-command usage, independent community disclaimer, and Rave.dj third-party rendering terms.</p>
      <div class="url-row">
        <input id="terms-url" class="url-box" type="text" readonly value="/terms" />
        <button class="btn copy" onclick="copyUrl('terms-url', this)">Copy Link</button>
        <a class="btn open" href="/terms">Open Page →</a>
      </div>
    </div>

    <footer>
      Served by <code>web_server.py</code> • Health check available at <a href="/health" style="color: var(--cyan);">/health</a>
    </footer>
  </div>

  <script>
    const origin = window.location.origin;
    document.getElementById('privacy-url').value = origin + '/privacy';
    document.getElementById('terms-url').value = origin + '/terms';

    async function copyUrl(id, btn) {
      const input = document.getElementById(id);
      try {
        await navigator.clipboard.writeText(input.value);
      } catch (_) {
        input.select();
        document.execCommand('copy');
      }
      const prev = btn.textContent;
      btn.textContent = '✓ Copied!';
      btn.style.background = '#10b981';
      setTimeout(() => {
        btn.textContent = prev;
        btn.style.background = '';
      }, 1800);
    }
  </script>
</body>
</html>
"""


@web.middleware
async def permissive_headers_middleware(
    request: web.Request, handler: web.Callable[[web.Request], web.StreamResponse]
) -> web.StreamResponse:
    response = await handler(request)
    response.headers["Access-Control-Allow-Origin"] = "*"
    return response


def create_web_app() -> web.Application:
    app = web.Application(middlewares=[permissive_headers_middleware])

    async def handle_index(_: web.Request) -> web.Response:
        return web.Response(text=INDEX_HUB_HTML, content_type="text/html", charset="utf-8")

    async def handle_privacy(_: web.Request) -> web.Response:
        html = PRIVACY_HTML_PATH.read_text(encoding="utf-8")
        return web.Response(text=html, content_type="text/html", charset="utf-8")

    async def handle_terms(_: web.Request) -> web.Response:
        html = TERMS_HTML_PATH.read_text(encoding="utf-8")
        return web.Response(text=html, content_type="text/html", charset="utf-8")

    async def handle_health(_: web.Request) -> web.Response:
        return web.json_response(
            {
                "status": "ok",
                "service": "rave-dj-discord-bot",
                "endpoints": ["/privacy", "/terms", "/health"],
            }
        )

    app.router.add_get("/", handle_index)
    app.router.add_get("/privacy", handle_privacy)
    app.router.add_get("/privacy-policy", handle_privacy)
    app.router.add_get("/privacy_policy.html", handle_privacy)
    app.router.add_get("/terms", handle_terms)
    app.router.add_get("/tos", handle_terms)
    app.router.add_get("/terms_of_service.html", handle_terms)
    app.router.add_get("/health", handle_health)
    return app


async def start_background_web_server(
    host: str = "0.0.0.0", port: int = 8080
) -> web.AppRunner:
    """Start the legal & health HTTP server inside an existing asyncio event loop."""
    app = create_web_app()
    runner = web.AppRunner(app, access_log=None)
    await runner.setup()
    site = web.TCPSite(runner, host=host, port=port)
    await site.start()
    logger.info("Legal & Health web server listening on http://%s:%d (/privacy, /terms)", host, port)
    return runner


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )
    port = int(os.getenv("PORT", os.getenv("WEB_SERVER_PORT", "8080")))
    app = create_web_app()
    web.run_app(app, host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
