# Privacy Policy — Rave.dj Discord Bot

**Effective Date:** November 28, 2026  
**Last Updated:** November 28, 2026

This Privacy Policy explains how the **Rave.dj Discord Bot** ("the Bot", "we", "us", or "our") handles information when you invite or interact with the Bot on Discord.

> **Disclaimer:** The Rave.dj Discord Bot is an independent community-built integration and is not officially affiliated with, endorsed by, or operated by Discord Inc. or Rave Inc. (`rave.dj`).

---

## 1. Summary at a Glance

- **No Persistent Database:** The Bot does **not** use a database or permanently store personal data.
- **No Chat Spying:** The Bot does **not** use Discord's `MESSAGE_CONTENT` intent and **cannot** read regular text messages in your server.
- **No Voice Listening or Recording:** In Voice and Stage channels, the Bot connects **self-deafened** (`self_deaf=True`). It only *streams* music outward and never receives, records, or analyzes user microphone audio.
- **Transient Processing Only:** Information is processed strictly in memory (RAM) to fulfill commands you explicitly run (such as `/makemashup`, `/makemix`, `/crate`, and `/play`) and is discarded automatically once the action finishes or the Bot restarts.

---

## 2. Information We Process

When you interact with the Bot via Discord Slash Commands, buttons, dropdown menus, or modals, the Bot temporarily processes the following data in memory:

### 2.1 Discord Identifiers & Public Profile Metadata
- **User ID, Display Name, and Avatar URL:** Used to attribute who requested a mashup, added a song to `/crate`, or queued a track in voice, and to display your name/avatar in the resulting Discord embed footer.
- **Server (Guild) ID & Server Name:** Used to keep voice queues and collaborative `/crate` sessions isolated per Discord server and to check your server's file-upload size limit (`filesize_limit`).
- **Channel & Voice State Information:** Text Channel IDs (to deliver finished mashup/mix messages if rendering exceeds Discord's 15-minute interaction token window) and Voice/Stage Channel IDs (to connect when requested and to automatically disconnect when all human listeners leave).

### 2.2 User-Submitted Command Inputs
- **Song Queries, Links, and Custom Titles:** Search terms, YouTube video/playlist URLs, Spotify track/album/playlist URLs, Rave.dj URLs, and optional custom mashup/mix titles that you submit via slash commands or the **Add Song(s)** modal.

---

## 3. Information We Do NOT Collect

We design the Bot around data minimization and least-privilege access:

1. **Regular Chat Messages:** We do not request or enable the `MESSAGE_CONTENT` privileged intent.
2. **Server Member Rosters:** We do not request or enable the `GUILD_MEMBERS` or `GUILD_PRESENCES` privileged intents.
3. **Voice Audio / Microphone Data:** The Bot never listens to, transcribes, or records voice chat participants.
4. **Personal Contact or Billing Details:** We never collect email addresses, real names, IP addresses, location data, cookies, or payment details.

---

## 4. How We Use Information & Legal Basis (GDPR / UK GDPR)

We process transient command data solely to provide the features you explicitly trigger:
- Resolving song searches and links into playable YouTube track IDs;
- Submitting mashup (`MASHUP`) and DJ set (`MIX`) generation jobs to `https://rave.dj/mix`;
- Polling render progress and delivering the finished Rave.dj link and MP4/MP3 media to your Discord channel;
- Managing per-server voice playback queues and collaborative `/crate` tracklists.

For users in the **European Economic Area (EEA)**, **United Kingdom**, and **Switzerland**, processing is performed to fulfill a user-initiated service request (Article 6(1)(b) GDPR) and under our legitimate interest in operating a functional, abuse-resistant Discord bot (Article 6(1)(f) GDPR).

---

## 5. Third-Party Services & Data Sharing

We never sell, rent, or trade user data. To execute your commands, **only your song inputs/track IDs** (never your Discord User ID or Server ID) are transmitted to the following external services:

| Service | Data Sent by the Bot | Purpose | Privacy Policy |
| :--- | :--- | :--- | :--- |
| **Discord Inc.** | Bot embeds, media attachments, slash-command responses, encrypted voice audio packets | Delivering Bot responses and streaming audio in Discord | [discord.com/privacy](https://discord.com/privacy) |
| **Rave.dj (Rave Inc.)** | Selected YouTube Video IDs and optional custom mix title (authenticated via an anonymous, non-personal session token) | Generating AI mashups & DJ mixes and hosting resulting MP4/MP3 streams | [rave.dj/privacy.html](https://rave.dj/privacy.html) |
| **YouTube ( via Rave.dj Search API )** | Song search queries, YouTube video IDs, or playlist IDs | Looking up song titles, durations, and thumbnails | [policies.google.com/privacy](https://policies.google.com/privacy) |
| **Spotify AB** | Public Spotify track, album, or playlist IDs (when a Spotify link is pasted) | Reading public track titles and artist names via public embed/oEmbed pages without logging into any user account | [spotify.com/legal/privacy-policy](https://www.spotify.com/legal/privacy-policy/) |

> **Note on Generated Rave.dj Links:** When you run `/makemashup` or `/makemix`, the resulting video/audio mix is hosted on `rave.dj` (`https://rave.dj/<id>`) and posted to the Discord channel where you invoked the command. Anyone with that link can view or listen to the generated mix subject to Rave.dj's Terms and Privacy Policy.

---

## 6. Data Retention & Deletion

- **In-Memory Queues & Crates:** Voice playback queues (`/queue`) and collaborative server crates (`/crate`) live exclusively in volatile RAM. You can erase them immediately at any time by running **`/leave`** (clears the voice queue) and **`/crate clear`** (empties the server crate).
- **Search Autocomplete Cache:** Short-lived YouTube search results used for `/makemashup` autocomplete contain no user identifiers, are capped at 200 queries in RAM, and are cleared automatically.
- **Process Restart / Bot Removal:** Restarting the Bot or removing the Bot from your Discord server immediately clears all in-memory state associated with your server.
- **Discord Chat Messages:** Messages and file attachments posted by the Bot in your Discord channels remain in Discord until deleted by you or a server moderator.
- **Rave.dj Hosted Media:** Mixes rendered on Rave.dj are stored and periodically archived/purged by Rave Inc. under their own data-retention policies.

---

## 7. Data Security

- All communication between the Bot, Discord, Rave.dj, and Spotify occurs over **HTTPS / TLS**.
- Discord voice streams are encrypted in transit using Discord's required transport encryption protocols via `PyNaCl` / `libopus`.
- The Bot operates with minimal Discord permissions (`Send Messages`, `Embed Links`, `Attach Files`, `Connect`, `Speak`) and zero privileged gateway intents.

---

## 8. Children's Privacy

The Bot is intended solely for individuals who meet Discord's minimum age requirement (**13 years of age**, or the applicable higher age of digital consent in your jurisdiction, such as **13–16** across EEA member states). We do not knowingly collect personal information from children.

---

## 9. Your Privacy Rights

Depending on your jurisdiction (including the EU/EEA under GDPR, the UK, Brazil under LGPD, and California under CCPA/CPRA), you may have rights to access, rectify, erase, or object to the processing of your personal data.

Because the Bot stores **no persistent user data** outside volatile memory:
- You can clear active server session data instantly using **`/crate clear`** and **`/leave`**;
- You can delete any Bot message in your server using standard Discord message management;
- You may contact the Bot operator below for any privacy inquiry or assistance.

---

## 10. Changes to This Privacy Policy

We may update this Privacy Policy from time to time to reflect new Bot commands, Discord API updates, or changes to Rave.dj's platform. Material changes will be reflected by updating the **Last Updated** date at the top of this document.

---

## 11. Contact Information

If you have questions or requests regarding this Privacy Policy or the Bot's data practices, please contact the Bot operator:

- **Bot Operator / Maintainer:** [festbrownosm-ui](https://github.com/festbrownosm-ui)
- **Source Repository:** [https://github.com/festbrownosm-ui/Rave.dj-bot](https://github.com/festbrownosm-ui/Rave.dj-bot)
- **Privacy Inquiries & Support:** [Open an Issue on GitHub](https://github.com/festbrownosm-ui/Rave.dj-bot/issues)
