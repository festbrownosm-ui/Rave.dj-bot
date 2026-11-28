#!/usr/bin/env python3
"""Main entrypoint for the Rave.dj Discord Bot (`/makemashup`, `/makemix`, `/crate`, Voice Booth)."""

from __future__ import annotations

import asyncio
import logging
import sys

import discord
from discord import app_commands
from discord.ext import commands

from audio import AudioManager
from cogs import COGS
from config import BotConfig
from ravedj import RaveDJClient, TrackResolver
from ui.embeds import COLOR_MAGENTA

logger = logging.getLogger("ravedj.bot")


class RaveDJBot(commands.Bot):
    """Discord bot connecting Slash Commands & Voice Channels to https://rave.dj/mix."""

    def __init__(self, config: BotConfig) -> None:
        # Only non-privileged intents needed (`guilds` + `voice_states`) — works out of the box!
        intents = discord.Intents.none()
        intents.guilds = True
        intents.voice_states = True

        super().__init__(
            command_prefix=commands.when_mentioned,
            intents=intents,
            help_command=None,
            activity=discord.Activity(
                type=discord.ActivityType.listening,
                name="/makemashup • rave.dj/mix",
            ),
        )
        self.config = config
        self.rave_client = RaveDJClient(
            base_url=config.ravedj_base_url,
            api_url=config.ravedj_api_url,
            yt_api_url=config.ravedj_yt_api_url,
        )
        self.resolver = TrackResolver(self.rave_client)
        self.audio_manager = AudioManager(
            default_volume=config.default_volume,
            idle_disconnect_seconds=config.voice_idle_disconnect_seconds,
            ffmpeg_executable=config.ffmpeg_executable,
        )
        self._web_runner = None

    async def setup_hook(self) -> None:
        if self.config.web_server_port > 0:
            from web_server import start_background_web_server

            try:
                self._web_runner = await start_background_web_server(
                    host="0.0.0.0", port=self.config.web_server_port
                )
            except OSError as exc:
                logger.warning("Legal web server port %d busy (%s); continuing.", self.config.web_server_port, exc)

        await self.rave_client.start()
        # Pre-warm anonymous Firebase auth token & dynamic Env discovery
        try:
            await self.rave_client.get_token()
            logger.info("Authenticated anonymous Rave.dj session (%s)", self.rave_client.api_url)
        except Exception as exc:
            logger.warning("Initial Rave.dj pre-warm warning (will retry on command): %s", exc)

        for ext in COGS:
            await self.load_extension(ext)
            logger.info("Loaded extension: %s", ext)

        # Register built-in /help slash command
        self._register_help_command()

        # Sync slash commands (instant per-guild sync when DISCORD_DEV_GUILD_IDS is set)
        if self.config.dev_guild_ids:
            for gid in self.config.dev_guild_ids:
                guild_obj = discord.Object(id=gid)
                self.tree.copy_global_to(guild=guild_obj)
                synced = await self.tree.sync(guild=guild_obj)
                logger.info("Synced %d slash commands to dev guild %s", len(synced), gid)
        else:
            synced = await self.tree.sync()
            logger.info("Synced %d global slash commands", len(synced))

    def _register_help_command(self) -> None:
        @self.tree.command(
            name="help",
            description="View all Rave.dj Mashup, DJ Mix, Crate, and Voice Booth commands!",
        )
        async def help_cmd(interaction: discord.Interaction) -> None:
            embed = discord.Embed(
                title="🎧 Rave.dj Discord Bot — Command Deck",
                url="https://rave.dj/mix",
                description=(
                    "Create AI-powered 2-song **Mashups** and 10–500 song **DJ Sets** "
                    "from [rave.dj/mix](https://rave.dj/mix), download HD MP4/MP3s, "
                    "and spin them live in your Discord Voice Channel!"
                ),
                color=COLOR_MAGENTA,
            )
            embed.add_field(
                name="🔥 2-Song AI Mashups & Discovery",
                value=(
                    "• `/makemashup song1 song2 [title] [auto_play]` — Blend any 2 YouTube/Spotify songs\n"
                    "• `/trending [category]` — Browse today's top Mashups & DJ Mixes\n"
                    "• `/inspect <rave_url>` — Reveal the hidden songs inside any Rave.dj mix\n"
                    "• `/status <rave_url>` — Track a rendering Rave.dj link live"
                ),
                inline=False,
            )
            embed.add_field(
                name="🎛️ Multi-Song DJ Sets & Server Crate (10–500 Songs)",
                value=(
                    "• `/makemix source [title] [auto_fill] [shuffle] [auto_play]` — Mix a YT/Spotify playlist, album, or song list\n"
                    "• `/crate view` — Open the interactive collaborative Crate panel\n"
                    "• `/crate add <songs_or_playlist>` — Drop tracks into the server crate\n"
                    "• `/crate remove <position>` / `/crate clear` — Edit the crate\n"
                    "• `/crate build` — Mix the whole server crate on Rave.dj!"
                ),
                inline=False,
            )
            embed.add_field(
                name="🔊 Discord Voice Channel DJ Booth",
                value=(
                    "• `/play <rave_url>` — Stream any Rave.dj mashup/mix in Voice (auto-remakes old mixes!)\n"
                    "• `/nowplaying` — Live seek bar + interactive ⏯️ ⏭️ 🔁 ⏹️ buttons\n"
                    "• `/queue` • `/skip` • `/pause` • `/resume` • `/volume` • `/loop` • `/join` • `/leave`\n"
                    "• `/privacy` — View how the Bot handles data & privacy"
                ),
                inline=False,
            )
            embed.set_footer(text="Supports YouTube URLs, Spotify tracks/albums/playlists, or plain song names!")
            await interaction.response.send_message(embed=embed)

        @self.tree.command(
            name="privacy",
            description="View the Rave.dj Discord Bot Privacy Policy and data-handling summary.",
        )
        async def privacy_cmd(interaction: discord.Interaction) -> None:
            embed = discord.Embed(
                title="🔒 Privacy Policy — Rave.dj Discord Bot",
                url=self.config.privacy_policy_url or None,
                description=(
                    "**Effective Date:** November 28, 2026\n\n"
                    "• **Zero Persistent Database:** No user database, analytics trackers, or command logs are stored.\n"
                    "• **No Chat Spying:** Discord's `MESSAGE_CONTENT` intent is disabled — regular chat messages cannot be read.\n"
                    "• **Self-Deafened Voice:** Connects with `self_deaf=True` to stream music outward only; never listens to or records microphone audio.\n"
                    "• **Transient RAM State Only:** Voice queues (`/queue`) and server crates (`/crate`) live solely in volatile memory and can be cleared instantly with `/leave` and `/crate clear`.\n"
                    "• **Third-Party Music Resolution:** Only song search queries / track IDs (never your Discord ID) are sent to [Rave.dj](https://rave.dj/privacy.html), YouTube, or public Spotify embed endpoints."
                ),
                color=COLOR_MAGENTA,
            )
            embed.set_footer(text="See PRIVACY_POLICY.md / privacy_policy.html in the project repository for full details.")

            if self.config.privacy_policy_url:
                view = discord.ui.View()
                view.add_item(
                    discord.ui.Button(
                        label="Read Full Privacy Policy",
                        emoji="📄",
                        style=discord.ButtonStyle.link,
                        url=self.config.privacy_policy_url,
                    )
                )
                await interaction.response.send_message(embed=embed, view=view, ephemeral=True)
            else:
                await interaction.response.send_message(embed=embed, ephemeral=True)

    async def on_ready(self) -> None:
        if self.user:
            logger.info(
                "Rave.dj Bot online as %s (ID: %s) across %d guild(s)",
                self.user,
                self.user.id,
                len(self.guilds),
            )

    async def on_voice_state_update(
        self,
        member: discord.Member,
        before: discord.VoiceState,
        after: discord.VoiceState,
    ) -> None:
        # If the bot itself was disconnected by a moderator, clean up guild player state
        if self.user and member.id == self.user.id and before.channel and after.channel is None:
            player = self.audio_manager.get_player(member.guild.id, self.loop)
            await player.stop_and_disconnect()
            return

        # If all human listeners left the bot's voice channel, pause & disconnect cleanly
        vc = member.guild.voice_client
        if isinstance(vc, discord.VoiceClient) and vc.channel:
            non_bots = [m for m in vc.channel.members if not m.bot]
            if not non_bots:
                player = self.audio_manager.get_player(member.guild.id, self.loop)
                await player.stop_and_disconnect()

    async def close(self) -> None:
        logger.info("Shutting down Rave.dj Bot...")
        if self._web_runner is not None:
            await self._web_runner.cleanup()
            self._web_runner = None
        await self.audio_manager.shutdown_all()
        await self.rave_client.close()
        await super().close()


def main() -> None:
    config = BotConfig()
    logging.basicConfig(
        level=getattr(logging, config.log_level, logging.INFO),
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )

    try:
        config.validate_for_discord()
    except ValueError as err:
        logger.error("%s", err)
        sys.exit(1)

    bot = RaveDJBot(config)
    try:
        bot.run(config.discord_token, log_handler=None)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
