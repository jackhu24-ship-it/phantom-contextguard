# -*- coding: utf-8 -*-
"""
Build the PHANToM ContextGuard demo video for Codegeist 2026.

Reuses the sovereign Hollywood 1440P template from the mother library
(00_System/Templates/Hollywood_1440P_Video/hollywood_1440p_demo_video_template.py)
with Edge-TTS narration instead of the robotic SAPI fallback.
"""

import asyncio
import importlib.util
import subprocess
from pathlib import Path

TEMPLATE_PATH = Path(
    r"G:\我的雲端硬碟\260803_opencode\00_System\Templates\Hollywood_1440P_Video\hollywood_1440p_demo_video_template.py"
)

OUT_DIR = Path(__file__).resolve().parent
OUTPUT_MP4 = OUT_DIR / "PHANToM_ContextGuard_Demo_1440P.mp4"
SCRATCH = OUT_DIR / "_video_build"

VOICE = "en-US-GuyNeural"
RATE = "-4%"

ACTS = [
    {
        "act_idx": 1,
        "act_title": "THE RELEASE READINESS GAP",
        "focus_layer": "PROBLEM",
        "sentences": [
            "Every Jira issue that reaches release without verified context becomes a production incident waiting to happen.",
            "Acceptance criteria, testing evidence, rollback plans and technical scope are often missing, incomplete, or buried in prose.",
            "PHANToM ContextGuard closes that gap with a deterministic release gate that runs entirely inside Atlassian Forge.",
        ],
    },
    {
        "act_idx": 2,
        "act_title": "DETERMINISTIC CONTEXT AUDIT",
        "focus_layer": "ALGO",
        "sentences": [
            "The analyzer flattens Atlassian Document Format recursively, then audits four required sections with zero L L M guesswork.",
            "It also detects high risk surfaces: authentication, schema changes, payments, and breaking A P I changes.",
            "Scoring is fully reproducible. In our benchmark it averaged three point four microseconds per issue payload.",
        ],
    },
    {
        "act_idx": 3,
        "act_title": "LIVE JIRA EXPERIENCE",
        "focus_layer": "PRODUCT",
        "sentences": [
            "Inside every Jira issue, the Release Gate panel shows readiness, missing sections, and risk flags in real time.",
            "A sparse ticket is blocked immediately. Complete context flips the badge to PASS, release ready.",
            "One click re-runs the audit. No external egress, no personal data storage, everything stays inside Atlassian.",
        ],
    },
    {
        "act_idx": 4,
        "act_title": "ROVO AGENT AND MCP SERVER",
        "focus_layer": "EXTENSIBILITY",
        "sentences": [
            "The same engine powers a Rovo Agent and an Atlassian M C P server.",
            "It exposes analyze issue context and verify release gate as tools that any A I workflow can invoke.",
            "That means human reviewers and autonomous agents share one deterministic source of truth.",
        ],
    },
    {
        "act_idx": 5,
        "act_title": "IMPACT AND GET STARTED",
        "focus_layer": "OUTCOME",
        "sentences": [
            "PHANToM ContextGuard is live in production version two point three point zero, and is eligible for Runs on Atlassian.",
            "It turns subjective release approvals into an auditable, sub-millisecond decision.",
            "Install it from the link in our submission, and ship with confidence.",
        ],
    },
]


def load_template():
    spec = importlib.util.spec_from_file_location("hollywood_template", str(TEMPLATE_PATH))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def make_edge_tts(original_tts):
    def generate_speech_wav(text: str, output_wav):
        output_wav = Path(output_wav)
        output_wav.parent.mkdir(parents=True, exist_ok=True)
        mp3_path = output_wav.with_suffix(".mp3")

        async def synth():
            import edge_tts
            await edge_tts.Communicate(text, VOICE, rate=RATE).save(str(mp3_path))

        try:
            asyncio.run(synth())
            subprocess.run(
                ["ffmpeg", "-y", "-i", str(mp3_path), "-af", "apad=pad_dur=0.5", "-ar", "44100", "-ac", "1", str(output_wav)],
                check=True,
                capture_output=True,
            )
        except Exception as exc:
            print(f"[WARN] edge-tts failed ({exc}); falling back to SAPI")
            original_tts(text, output_wav)
        finally:
            mp3_path.unlink(missing_ok=True)

    return generate_speech_wav


def make_progressive_subtitles(mod):
    """Reveal subtitle words in step with the sentence progress (no sentence-ahead lag)."""
    state = {"prog": 0.0}
    orig_render = mod.render_scene

    def render_scene(act_idx, progress, sentence_idx, title, act_title):
        state["prog"] = progress
        return orig_render(act_idx, progress, sentence_idx, title, act_title)

    mod.render_scene = render_scene

    def draw_subtitles(draw, current_text):
        draw.rounded_rectangle([60, 1150, 2500, 1330], radius=12, fill=(10, 16, 28), outline=mod.CYAN_ACCENT, width=3)
        draw.text((85, 1165), "[AI NARRATOR] VERBATIM SPEECH SYNCHRONIZED", font=mod.font_sub_head, fill=mod.GOLD_ACCENT)
        words = current_text.split()
        if not words:
            return
        reveal = min(1.0, state["prog"] + 0.10)
        n = min(len(words), max(2, int(round(len(words) * reveal))))
        line1, line2 = "", ""
        for w in words[:n]:
            if len(line1) + len(w) < 85:
                line1 += (" " if line1 else "") + w
            else:
                line2 += (" " if line2 else "") + w
        draw.text((85, 1210), line1, font=mod.font_sub_text, fill=mod.PURE_WHITE)
        if line2:
            draw.text((85, 1265), line2, font=mod.font_sub_text, fill=mod.PURE_WHITE)

    mod.draw_subtitles = draw_subtitles


def make_synced_timeline(mod):
    """Align audio and video per sentence: the template adds 0.35 s of held video
    after each sentence, which cumulatively pushes the voice ahead of the visuals.
    Compensate by shortening the measured duration and doubling frame resolution."""
    mod.FPS = 10
    orig_duration = mod.get_audio_duration

    def duration(path):
        return max(0.4, orig_duration(path) - 0.35)

    mod.get_audio_duration = duration


def main():
    mod = load_template()
    original_tts = mod.generate_speech_wav
    mod.generate_speech_wav = make_edge_tts(original_tts)
    make_progressive_subtitles(mod)
    make_synced_timeline(mod)
    mod.render_hollywood_demo_video(
        output_mp4=OUTPUT_MP4,
        brand_title="PHANToM ContextGuard // Deterministic Jira Release Gate",
        acts_script=ACTS,
        scratch_dir=SCRATCH,
    )


if __name__ == "__main__":
    main()
