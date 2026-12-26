"""Unit tests for the advanced /vyro helper scripts and skill integrity.

Run: python -m unittest discover -s scripts/tests
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = SKILL_DIR / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import audio_mixer
import poster_and_verify
import preflight_check
import scaffold_run


class SkillIntegrityTest(unittest.TestCase):
    def test_required_files_exist(self):
        repo_root = SKILL_DIR.parents[1]
        repo_required = [
            "README.md",
            "plugin.json",
            "LICENSE",
            ".claude-plugin/marketplace.json",
            ".claude-plugin/plugin.json",
            ".codex-plugin/plugin.json",
            "docs/other-agents.md",
            "skills/vyro-slim/SKILL.md",
        ]
        for rel in repo_required:
            self.assertTrue((repo_root / rel).exists(), f"Missing repo file: {rel}")

        required = [
            "SKILL.md",
            "slim.md",
            "references/step-1-inspect.md",
            "references/step-2-plan.md",
            "references/step-3-compose.md",
            "references/step-4-deliver.md",
            "references/tones.md",
            "references/audio.md",
            "references/qa-and-accessibility.md",
            "templates/vyro-plan.template.md",
            "templates/composition-brief.template.md",
            "templates/sfx-timeline.template.json",
            "templates/standalone-stage.html",
            "scripts/analyze_music_cues.py",
            "scripts/preflight_check.py",
            "scripts/scaffold_run.py",
            "scripts/audio_mixer.py",
            "scripts/poster_and_verify.py",
            "assets/music/README.md",
            "assets/sfx/sfx-analysis.json",
            "assets/sfx/sfx-analysis.md",
        ]
        for rel in required:
            self.assertTrue((SKILL_DIR / rel).exists(), f"Missing required file: {rel}")

    def test_manifests_and_templates_parse(self):
        repo_root = SKILL_DIR.parents[1]
        plugin = json.loads((repo_root / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "vyro")

        for mf in [
            ".claude-plugin/marketplace.json",
            ".claude-plugin/plugin.json",
            ".codex-plugin/plugin.json",
        ]:
            data = json.loads((repo_root / mf).read_text(encoding="utf-8"))
            self.assertEqual(data["name"], "vyro")

        tpl = json.loads((SKILL_DIR / "templates" / "sfx-timeline.template.json").read_text(encoding="utf-8"))
        self.assertIn("music", tpl)
        self.assertIn("sfx", tpl)

        # Every file referenced in sfx-timeline.template.json must exist in assets/
        music_rel = tpl["music"]["path"]
        self.assertTrue((SKILL_DIR / "assets" / music_rel).exists(), f"Missing music: {music_rel}")
        for cue in tpl["sfx"]:
            self.assertTrue((SKILL_DIR / "assets" / cue["path"]).exists(), f"Missing SFX: {cue['path']}")

    def test_preflight_reports_healthy_assets(self):
        report = preflight_check.run_preflight(SKILL_DIR)
        self.assertTrue(report["assets"]["healthy"])
        self.assertEqual(report["assets"]["musicTracks"], 5)
        self.assertEqual(report["assets"]["musicCuePresets"], 5)
        self.assertEqual(report["assets"]["sfxFiles"], 260)


class ScaffoldAndPlanTest(unittest.TestCase):
    def test_scaffold_and_timestamp_fallback(self):
        with tempfile.TemporaryDirectory() as td:
            proj = Path(td)
            res1 = scaffold_run.scaffold(
                project_dir=proj,
                skill_dir=SKILL_DIR,
                tone="yc-parody",
                fmt="vertical",
                music="vol-9",
                force_timestamp=False,
                copy_stage_template=True,
            )
            out1 = Path(res1["outputDir"])
            self.assertEqual(out1.name, "vyro-output")
            self.assertTrue((out1 / "composition" / "index.html").exists())
            self.assertTrue((out1 / "composition" / res1["music"]).exists())
            self.assertEqual(len(res1["cues"]), 2)

            # Second run should auto-timestamp to avoid overwriting
            res2 = scaffold_run.scaffold(
                project_dir=proj,
                skill_dir=SKILL_DIR,
                tone="default",
                fmt="landscape",
                music=None,
                force_timestamp=False,
                copy_stage_template=False,
            )
            self.assertTrue(Path(res2["outputDir"]).name.startswith("vyro-output-"))

    def test_validate_plan_pass_and_duration_fail(self):
        with tempfile.TemporaryDirectory() as td:
            plan = Path(td) / "vyro-plan.md"
            plan.write_text(
                "\n".join(
                    [
                        "## Storyboard",
                        "### Scene 1 — Hook — 3.0s",
                        '"Stop shipping silent screenshots."',
                        "### Scene 2 — Reveal — 4.0s",
                        '"Meet DemoApp."',
                        "### Scene 3 — Flow — 9.0s",
                        "Shows the editor running live.",
                        "### Scene 4 — Outro — 4.0s",
                        '"demo.app"',
                    ]
                ),
                encoding="utf-8",
            )
            res_ok = scaffold_run.validate_plan(plan)
            self.assertTrue(res_ok["valid"])
            self.assertEqual(res_ok["totalDuration"], 20.0)

            res_bad = scaffold_run.validate_plan(plan, expected_duration=15.0)
            self.assertFalse(res_bad["valid"])


class AudioMixerTest(unittest.TestCase):
    def test_build_command_with_music_sfx_and_vo_ducking(self):
        with tempfile.TemporaryDirectory() as td:
            fake_vo = Path(td) / "vo.wav"
            fake_vo.write_bytes(b"RIFF")
            timeline = {
                "duration": 20.0,
                "sample_rate": 48000,
                "loudnorm": True,
                "target_lufs": -14.0,
                "true_peak_db": -1.5,
                "music": {
                    "path": "music/happy-beats-business-moves-vol-1-by-ende-dot-app.mp3",
                    "volume": 0.34,
                    "fade_in": 0.25,
                    "fade_out": 1.2,
                },
                "voiceover": {"path": str(fake_vo), "start": 0.2, "volume": 1.0},
                "sfx": [
                    {"path": "sfx/impact/impactSoft_medium_001.ogg", "time": 0.15, "volume": 0.65},
                    {"path": "sfx/interface/click_003.ogg", "time": 5.0, "volume": 0.6},
                ],
            }
            cmd, resolved = audio_mixer.build_ffmpeg_command(
                timeline=timeline,
                timeline_dir=Path(td),
                skill_dir=SKILL_DIR,
                output_path=Path(td) / "master.wav",
            )
            self.assertEqual(len(resolved), 4)
            fc = cmd[cmd.index("-filter_complex") + 1]
            self.assertIn("sidechaincompress", fc)
            self.assertIn("loudnorm=I=-14.0", fc)
            self.assertIn("adelay=5000|5000", fc)


class PosterVerifyTest(unittest.TestCase):
    def test_parse_fps(self):
        self.assertAlmostEqual(poster_and_verify._parse_fps("30/1"), 30.0)
        self.assertAlmostEqual(poster_and_verify._parse_fps("30000/1001"), 29.97, places=2)


if __name__ == "__main__":
    unittest.main()
