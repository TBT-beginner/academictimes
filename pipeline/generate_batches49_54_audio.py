# -*- coding: utf-8 -*-
"""Generate Edge-TTS audio for Batches 49-54 (72 Senior + 72 Junior = 144 articles, 1584 MP3s)."""

import asyncio
import os
import sys
import edge_tts

PIPELINE_DIR = os.path.dirname(os.path.abspath(__file__))
PORTAL_DIR = os.path.abspath(os.path.join(PIPELINE_DIR, ".."))
sys.path.insert(0, PIPELINE_DIR)

from batch49_articles_data import BATCH49_SENIOR, BATCH49_JUNIOR
from batch50_articles_data import BATCH50_SENIOR, BATCH50_JUNIOR
from batch51_articles_data import BATCH51_SENIOR, BATCH51_JUNIOR
from batch52_articles_data import BATCH52_SENIOR, BATCH52_JUNIOR
from batch53_articles_data import BATCH53_SENIOR, BATCH53_JUNIOR
from batch54_articles_data import BATCH54_SENIOR, BATCH54_JUNIOR

VOICE_EN = "en-GB-RyanNeural"
VOICE_KEITA = "ja-JP-KeitaNeural"
VOICE_NANAMI = "ja-JP-NanamiNeural"


DONE_COUNT = 0
TOTAL_COUNT = 0


async def synth(sem: asyncio.Semaphore, text: str, voice: str, out_path: str, rate: str = "+0%"):
    global DONE_COUNT
    if os.path.exists(out_path) and os.path.getsize(out_path) > 500:
        DONE_COUNT += 1
        return True
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    async with sem:
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(text, voice, rate=rate)
                await asyncio.wait_for(comm.save(out_path), timeout=35)
                if os.path.exists(out_path) and os.path.getsize(out_path) > 500:
                    DONE_COUNT += 1
                    if DONE_COUNT % 100 == 0 or DONE_COUNT == TOTAL_COUNT:
                        print(f"[PROGRESS] {DONE_COUNT}/{TOTAL_COUNT}", flush=True)
                    return True
            except Exception as e:
                if os.path.exists(out_path) and os.path.getsize(out_path) <= 500:
                    try:
                        os.remove(out_path)
                    except OSError:
                        pass
                if attempt == 3:
                    print(f"[ERROR] {out_path}: {e}", flush=True)
                    return False
                await asyncio.sleep(1.5 * (attempt + 1))
    return False


def build_jobs(articles, is_junior: bool):
    jobs = []
    rate = "-10%" if is_junior else "+0%"
    base_prefix = os.path.join(PORTAL_DIR, "junior") if is_junior else PORTAL_DIR
    for art in articles:
        cat = art["category"]
        slug = art["slug"]
        audio_dir = os.path.join(base_prefix, cat, slug, "audio")
        jobs.append((art["title"], VOICE_EN, os.path.join(audio_dir, "headline.mp3"), rate))
        sents = art["sentences"]
        for i, s in enumerate(sents, 1):
            jobs.append((s["en"], VOICE_EN, os.path.join(audio_dir, f"s{i}.mp3"), rate))
        full_text = " ".join(s["en"] for s in sents)
        jobs.append((full_text, VOICE_EN, os.path.join(audio_dir, "full_body.mp3"), rate))
        for i, d in enumerate(art["dialogue"], 1):
            spk = str(d.get("speaker", "")).lower()
            voice = VOICE_KEITA if ("keita" in spk or "慶" in spk) else VOICE_NANAMI
            jobs.append((d["text"], voice, os.path.join(audio_dir, f"dlg_{i:02d}.mp3"), "+0%"))
    return jobs


async def main():
    global TOTAL_COUNT
    senior_all = (
        BATCH49_SENIOR + BATCH50_SENIOR + BATCH51_SENIOR
        + BATCH52_SENIOR + BATCH53_SENIOR + BATCH54_SENIOR
    )
    junior_all = (
        BATCH49_JUNIOR + BATCH50_JUNIOR + BATCH51_JUNIOR
        + BATCH52_JUNIOR + BATCH53_JUNIOR + BATCH54_JUNIOR
    )
    jobs = build_jobs(senior_all, is_junior=False) + build_jobs(junior_all, is_junior=True)
    TOTAL_COUNT = len(jobs)
    existing = sum(1 for (_, _, p, _) in jobs if os.path.exists(p) and os.path.getsize(p) > 500)
    print(f"Total audio jobs queued: {len(jobs)} ({len(senior_all) + len(junior_all)} articles), already exist: {existing}", flush=True)
    sem = asyncio.Semaphore(14)
    results = await asyncio.gather(*(synth(sem, t, v, p, r) for (t, v, p, r) in jobs))
    ok = sum(1 for r in results if r)
    print(f"Completed: {ok}/{len(jobs)} MP3 files.", flush=True)
    if ok != len(jobs):
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
