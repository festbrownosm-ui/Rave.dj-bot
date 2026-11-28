# 🎧 Rave.dj Discord Bot (`/makemashup` + Full DJ Suite)

A full-featured **Python (`discord.py` 2.x)** Discord bot powered by **[https://rave.dj/mix](https://rave.dj/mix)** that creates AI 2-song **Mashups**, 10–500 song **DJ Sets**, collaborative server **DJ Crates**, and streams finished mixes live in **Discord Voice & Stage Channels**.

> **Zero extra API keys required!** You only need your `DISCORD_TOKEN` — the bot speaks `rave.dj/mix`'s native async HTTP protocol directly (no slow headless Chromium browser needed!) and resolves **YouTube videos, YouTube playlists, Spotify tracks, Spotify albums, Spotify playlists, existing Rave.dj links, and plain song searches** out of the box.

---

## ✨ Features

- **🔥 `/makemashup` with Live Autocomplete**: Blend any two songs from YouTube, Spotify, or text search into an AI-generated mashup on `https://rave.dj/mix` — complete with real-time YouTube song autocomplete right inside Discord's slash-command bar!
- **📊 Live AI Build Stage Tracker**: Animated progress bar tracking Rave.dj's exact build pipeline (`INIT` → `DOWNLOAD` → `ANALYZE` → `GENERATE` → `SLICE` → `DICE` → `BUILD` → `RENDER` → `UPLOAD` → `COMPLETE`) with Rave.dj's generated portmanteau title & composite cover art.
- **📎 Smart Inline Media Uploads**: Automatically attaches the **720p HD `.mp4` video** (or `.mp3` audio fallback) directly in chat whenever it fits your server's Discord upload tier (`10 MB` / `50 MB` / `100 MB`), plus direct CDN links.
- **🎛️ `/makemix` Multi-Song DJ Sets (10–500 Tracks)**: Turn any YouTube playlist, Spotify playlist/album, or song list into a beat-matched AI party mix, with optional `auto_fill` if you supply fewer than Rave.dj's 10-track minimum.
- **🧰 Collaborative `/crate` Server Crate + Modal UI**: Friends in your Discord server can click **➕ Add Song(s)** (opens a Discord Modal!) or run `/crate add` to drop tracks into a shared server crate, shuffle it, and hit **🔥 Build Rave.dj Mix!** together.
- **🔊 Full Discord Voice & Stage Channel DJ Booth**: Stream finished Rave.dj MP3/MP4 mixes directly in voice with `/play`, `/nowplaying` (interactive ⏯️ ⏭️ 🔁 ⏹️ buttons + live seek bar), `/queue`, `/volume`, `/loop`, `/skip`, and automatic re-rendering (`remake`) of older archived Rave.dj links!

---

## 🚀 Quick Start

### 1. Prerequisites
- **Python 3.11+** (tested on Python 3.13)
- **FFmpeg** installed on your system *(only required for Voice Channel streaming)*:
  - **Ubuntu / Debian**: `sudo apt update && sudo apt install -y ffmpeg libopus0`
  - **macOS**: `brew install ffmpeg opus`
  - **Windows**: `winget install Gyan.FFmpeg`
  - **Docker**: Included automatically in the `Dockerfile`!

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Create Your Discord Bot Application
1. Go to the **[Discord Developer Portal](https://discord.com/developers/applications)** → **New Application**.
2. Open the **Bot** tab → click **Reset Token** and copy your token.
   *(No Privileged Gateway Intents are required! The bot only uses `guilds` and `voice_states`.)*
3. Open **OAuth2 → URL Generator**:
   - Check scopes: **`bot`** and **`applications.commands`**
   - Check bot permissions:
     - `Send Messages`
     - `Embed Links`
     - `Attach Files`
     - `Connect` *(for Voice)*
     - `Speak` *(for Voice)*
   - Open the generated URL to invite the bot to your Discord server!

### 4. Configure `.env` & Run
```bash
cp .env.example .env
# Edit .env and paste DISCORD_TOKEN=your_token_here
# (Optional) Set DISCORD_DEV_GUILD_IDS=123456789012345678 for instant 1-second slash command sync!

python bot.py
```

### 🐳 Run with Docker (Includes FFmpeg & Opus)
```bash
cp .env.example .env
# Add your DISCORD_TOKEN to .env
docker compose up --build -d
```

---

## 🧪 Test Rave.dj Without a Discord Token (`cli_demo.py`)

Want to try searching tracks, inspecting mixes, or submitting a live mashup from the terminal right away?
```bash
# View today's trending AI mashups on Rave.dj
python cli_demo.py trending

# Test resolving a song search or Spotify track URL
python cli_demo.py search "Daft Punk One More Time"

# Inspect the original tracks inside any Rave.dj link
python cli_demo.py inspect https://rave.dj/O900aqf7gglbNw

# Submit a real 2-song mashup to https://rave.dj/mix!
python cli_demo.py mashup "Daft Punk - One More Time" "Modjo - Lady Hear Me Tonight"
```

---

## 📜 Slash Commands Reference

| Command | Description |
| :--- | :--- |
| `/makemashup song1 song2 [title] [auto_play] [attach_media]` | Create a 2-song AI Mashup on `rave.dj/mix` (with live YouTube autocomplete!) |
| `/makemix source [title] [auto_fill] [shuffle] [max_tracks] [auto_play]` | Mix a YouTube/Spotify playlist, album, or song list into a 10–500 song DJ Set |
| `/crate view` | Open the interactive server DJ Crate builder (**➕ Add Song(s)** Modal, **🔀 Shuffle**, **🔥 Build Mix!**) |
| `/crate add <songs>` | Add song(s), YouTube playlists, or Spotify albums/playlists to the server crate |
| `/crate remove <position>` | Remove a track by number from the server crate |
| `/crate clear` | Clear all tracks from the server crate |
| `/crate build [title] [auto_fill] [auto_play]` | Submit the server crate to `rave.dj/mix` |
| `/trending [category]` | Browse today's hottest Rave.dj Mashups or DJ Mixes with interactive picker |
| `/inspect <rave_url_or_id>` | Show the original YouTube tracks inside any Rave.dj link |
| `/status <rave_url_or_id>` | Check or live-watch the build progress of any Rave.dj link |
| `/play <rave_url_or_id> [play_next]` | Stream any Rave.dj mashup/mix in your Discord Voice Channel |
| `/nowplaying` | Show current track, live seek bar, and interactive ⏯️ / ⏭️ / 🔁 / ⏹️ controls |
| `/queue` | View upcoming mashups & mixes in the voice queue |
| `/pause` / `/resume` / `/skip` | Control voice playback |
| `/volume <5-200>` | Adjust voice playback volume in real time |
| `/loop <off\|track\|queue>` | Toggle single-track or full-queue looping |
| `/join` / `/leave` | Connect to or disconnect from your voice channel |
| `/privacy` | View the Bot's data-handling summary & Privacy Policy link |
| `/help` | Display the full in-Discord command reference |

---

## 🗂️ Project Structure

```text
├── bot.py                # Discord bot entrypoint, intent config & slash command sync
├── config.py             # Typed .env configuration loader
├── cli_demo.py           # Terminal demo tool (works without a Discord token)
├── PRIVACY_POLICY.md     # Full Markdown Privacy Policy (ready for GitHub / Discord Dev Portal)
├── privacy_policy.html   # Styled standalone HTML Privacy Policy (ready for GitHub Pages)
├── ravedj/
│   ├── client.py         # Async Rave.dj REST client, Firebase anon auth & CDN downloader
│   ├── models.py         # Track, RaveContent, SourceMedia, CrateSession & stage constants
│   └── resolver.py       # Multi-source resolver (YouTube, Spotify tracks/albums/playlists, text)
├── audio/
│   └── player.py         # Per-guild Discord voice queue, FFmpeg streaming & volume/loop controls
├── cogs/
│   ├── delivery.py       # Live progress polling, >15min webhook fallback & attachment uploader
│   ├── mashup.py         # /makemashup (with autocomplete), /status, /inspect, /trending
│   ├── mix.py            # /makemix & collaborative /crate command group
│   └── voice.py          # /play, /nowplaying, /queue, /volume, /loop, /skip, /join, /leave
├── ui/
│   ├── embeds.py         # Neon-rave Discord Embed builders, progress & seek bars
│   └── views.py          # Interactive Buttons, Dropdown Menus & Add-Song Modal
├── tests/
│   └── test_ravedj.py    # Unit + live Rave.dj & Spotify integration test suite
├── Dockerfile            # Production container with Python 3.13 + FFmpeg + libopus
└── docker-compose.yml    # One-command Docker Compose deployment
```
