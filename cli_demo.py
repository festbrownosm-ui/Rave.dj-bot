#!/usr/bin/env python3
"""
Standalone CLI tester for the Rave.dj engine (no Discord token required!).

Examples:
  python3 cli_demo.py trending
  python3 cli_demo.py search "Daft Punk One More Time"
  python3 cli_demo.py inspect https://rave.dj/O900aqf7gglbNw
  python3 cli_demo.py mashup "Daft Punk - One More Time" "Modjo - Lady Hear Me Tonight" --no-wait
"""

from __future__ import annotations

import argparse
import asyncio

from ravedj import RaveDJClient, TrackResolver
from ui.embeds import render_bar


async def _run(args: argparse.Namespace) -> None:
    async with RaveDJClient() as client:
        resolver = TrackResolver(client)

        if args.command == "trending":
            items = await client.get_trending(style=args.style, limit=args.limit)
            print(f"\n🔥 Top {len(items)} Trending Rave.dj {args.style.title()}s:\n")
            for i, item in enumerate(items, start=1):
                print(
                    f"  {i}. {item.title} — {item.artist} ({item.duration_formatted})\n"
                    f"     Page : {item.rave_url}\n"
                    f"     MP3  : {item.audio_url}\n"
                    f"     MP4  : {item.video_url}"
                )

        elif args.command == "search":
            track = await resolver.resolve_single_track(args.query)
            print(
                f"\n✅ Resolved Track:\n"
                f"  Title    : {track.title}\n"
                f"  Artist   : {track.channel}\n"
                f"  Duration : {track.duration_formatted}\n"
                f"  YouTube  : {track.youtube_url}"
            )

        elif args.command == "inspect":
            content = await client.get_content(args.url_or_id)
            media = await client.get_content_media(args.url_or_id)
            print(
                f"\n🔎 {content.style_label}: {content.title} ({content.artist})\n"
                f"   Stage    : {content.stage} ({content.progress_percent}%)\n"
                f"   Duration : {content.duration_formatted}\n"
                f"   Rave URL : {content.rave_url}\n"
                f"   Video    : {content.video_url or 'N/A'}\n"
                f"   Audio    : {content.audio_url or 'N/A'}\n"
                f"   Tracks ({len(media)}):"
            )
            for idx, m in enumerate(media, start=1):
                print(f"     {idx}. {m.title} — {m.artist} ({m.youtube_url})")

        elif args.command == "mashup":
            t1, t2 = await asyncio.gather(
                resolver.resolve_single_track(args.song1),
                resolver.resolve_single_track(args.song2),
            )
            print(f"\n💿 Track 1: {t1.title} ({t1.duration_formatted}) -> {t1.youtube_url}")
            print(f"💿 Track 2: {t2.title} ({t2.duration_formatted}) -> {t2.youtube_url}")
            created = await client.create_mashup(t1, t2, title=args.title)
            print(
                f"\n🚀 Submitted to https://rave.dj/mix!\n"
                f"   AI Title : {created.title}\n"
                f"   Artist   : {created.artist}\n"
                f"   Live URL : {created.rave_url}\n"
                f"   Stage    : {created.stage}"
            )
            if args.no_wait:
                return

            async def _on_prog(c, elapsed: float) -> None:
                bar = render_bar(c.progress_percent)
                print(f"   [{int(elapsed):3d}s] {bar} {c.progress_percent:3d}% | {c.stage}: {c.stage_description}")

            done = await client.wait_for_completion(
                created.id, poll_interval=8.0, timeout=900.0, on_progress=_on_prog
            )
            print(
                f"\n🎉 Mashup Complete!\n"
                f"   Title : {done.title}\n"
                f"   URL   : {done.rave_url}\n"
                f"   MP4   : {done.video_url}\n"
                f"   MP3   : {done.audio_url}"
            )


def main() -> None:
    parser = argparse.ArgumentParser(description="Rave.dj Engine CLI Demo")
    sub = parser.add_subparsers(dest="command", required=True)

    p_trend = sub.add_parser("trending", help="List trending Rave.dj mashups or mixes")
    p_trend.add_argument("--style", choices=["MASHUP", "MIX"], default="MASHUP")
    p_trend.add_argument("--limit", type=int, default=5)

    p_search = sub.add_parser("search", help="Resolve a song query, YouTube link, or Spotify link")
    p_search.add_argument("query")

    p_insp = sub.add_parser("inspect", help="Inspect a Rave.dj URL or ID")
    p_insp.add_argument("url_or_id")

    p_mash = sub.add_parser("mashup", help="Create a 2-song AI Mashup on Rave.dj")
    p_mash.add_argument("song1")
    p_mash.add_argument("song2")
    p_mash.add_argument("--title", default=None)
    p_mash.add_argument("--no-wait", action="store_true", help="Submit and print URL without waiting")

    asyncio.run(_run(parser.parse_args()))


if __name__ == "__main__":
    main()
