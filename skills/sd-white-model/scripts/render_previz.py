"""JSON-driven headless Blender renderer for Seedance white-model pre-viz videos.

Usage:
    BLENDER_USER_RESOURCES=/tmp/blender_user \
      /Applications/Blender.app/Contents/MacOS/Blender \
      --background --factory-startup \
      --python skills/sd-white-model/scripts/render_previz.py -- \
      --spec scene.json --output out.mp4 \
      [--preset balanced|fast|quality|cpu-fast] \
      [--engine EEVEE|WORKBENCH|CYCLES] [--resolution 960x540] [--fps 24] \
      [--preview-dir ./previews] [--save-blend out.blend]
"""

from __future__ import annotations

import argparse
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import bpy  # noqa: E402
import blocky_rig as br  # noqa: E402


def _parse_resolution(raw: str) -> tuple[int, int]:
    cleaned = raw.strip().lower().replace("×", "x").replace(",", "x")
    parts = cleaned.split("x")
    if len(parts) != 2:
        raise argparse.ArgumentTypeError(f"Invalid --resolution {raw!r}; expected WIDTHxHEIGHT (e.g. 960x540)")
    try:
        return (int(parts[0]), int(parts[1]))
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"Invalid --resolution {raw!r}; expected integers") from exc


def parse_args() -> argparse.Namespace:
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []
    parser = argparse.ArgumentParser(description="Render blocky pre-viz MP4 from a JSON scene spec.")
    parser.add_argument("--spec", required=True, help="Path to JSON scene spec file.")
    parser.add_argument("--output", required=True, help="Output .mp4 file path.")
    parser.add_argument("--preview-dir", default=None, help="Optional dir to save start/mid/end PNG previews.")
    parser.add_argument("--save-blend", default=None, help="Optional path to save the generated .blend file.")
    parser.add_argument("--previews-only", action="store_true", help="Only render PNG previews without full MP4.")
    parser.add_argument(
        "--preset",
        default=None,
        choices=["fast", "balanced", "quality", "cpu-fast"],
        help="Override render quality/speed preset (fast=Workbench ~1s, balanced=EEVEE ~10-19s, quality=720p, cpu-fast=Cycles CPU).",
    )
    parser.add_argument(
        "--engine",
        default=None,
        help="Override render engine (EEVEE, WORKBENCH, CYCLES, AUTO).",
    )
    parser.add_argument(
        "--resolution",
        type=_parse_resolution,
        default=None,
        help="Override output resolution as WIDTHxHEIGHT (e.g. 960x540 or 854x480).",
    )
    parser.add_argument("--fps", type=int, default=None, help="Override frame rate (e.g. 16 or 24).")
    parser.add_argument("--samples", type=int, default=None, help="Override render sample count.")
    denoise_group = parser.add_mutually_exclusive_group()
    denoise_group.add_argument("--denoise", dest="denoise", action="store_true", default=None, help="Force Cycles denoising on.")
    denoise_group.add_argument("--no-denoise", dest="denoise", action="store_false", help="Force Cycles denoising off.")
    parser.add_argument(
        "--ffmpeg-preset",
        default=None,
        choices=["REALTIME", "GOOD", "BEST"],
        help="Override H.264 FFmpeg encoding speed preset.",
    )
    return parser.parse_args(argv)


def _scale_frame_if_needed(frame_val: int, src_fps: int, dst_fps: int, end_frame: int) -> int:
    if src_fps == dst_fps or src_fps <= 0:
        return int(frame_val)
    if frame_val <= 1:
        return 1
    scaled = int(round(1 + (frame_val - 1) * (dst_fps / float(src_fps))))
    return max(1, min(end_frame, scaled))


def build_from_spec(spec: dict, cli_overrides: dict | None = None) -> tuple[int, int]:
    br.reset_scene()

    ov = cli_overrides or {}
    render_cfg = spec.get("render", {})
    duration_sec = float(render_cfg.get("duration_sec", 5.0))
    aspect = str(render_cfg.get("aspect", "16:9"))

    # Precedence: CLI overrides > JSON explicit fields > preset defaults (default: balanced).
    # When CLI --preset is explicitly supplied, it overrides JSON quality/speed fields so
    # users can re-export any existing scene.json in fast/balanced/quality/cpu-fast mode.
    cli_preset = ov.get("preset")
    if cli_preset is not None:
        preset = cli_preset
        resolution = ov.get("resolution")
        fps_arg = ov.get("fps")
        engine = ov.get("engine")
        samples = ov.get("samples")
        denoise = ov.get("denoise")
        ffmpeg_preset = ov.get("ffmpeg_preset")
        crf = None
    else:
        preset = render_cfg.get("preset", "balanced")
        resolution = ov.get("resolution") or (
            tuple(render_cfg["resolution"]) if "resolution" in render_cfg else None
        )
        fps_arg = ov.get("fps") if ov.get("fps") is not None else (
            int(render_cfg["fps"]) if "fps" in render_cfg else None
        )
        engine = ov.get("engine") or render_cfg.get("engine")
        samples = ov.get("samples") if ov.get("samples") is not None else (
            int(render_cfg["samples"]) if "samples" in render_cfg else None
        )
        denoise = ov.get("denoise") if ov.get("denoise") is not None else render_cfg.get("denoise")
        ffmpeg_preset = ov.get("ffmpeg_preset") or render_cfg.get("ffmpeg_preset")
        crf = render_cfg.get("crf")

    start_frame, end_frame = br.configure_render(
        preset=preset,
        aspect=aspect,
        resolution=resolution,
        fps=fps_arg,
        duration_sec=duration_sec,
        engine=engine,
        samples=samples,
        denoise=denoise,
        ffmpeg_preset=ffmpeg_preset,
        crf=crf,
    )
    scene = bpy.context.scene
    fps = int(scene.render.fps)
    json_fps = int(render_cfg.get("fps", fps))

    print(
        f"RENDER_CONFIG: preset={scene.get('_previz_preset', preset)} "
        f"engine={scene.render.engine} res={scene.render.resolution_x}x{scene.render.resolution_y} "
        f"fps={fps} frames={end_frame - start_frame + 1} "
        f"ffmpeg={scene.get('_previz_ffmpeg_preset', 'REALTIME')}"
    )

    env_cfg = spec.get("environment", {})
    br.build_environment(
        style=str(env_cfg.get("style", "grid")),
        bg_color=env_cfg.get("bg_color", "#DCE1EA"),
        floor_color=env_cfg.get("floor_color", "#E6E9F0"),
        grid_color=env_cfg.get("grid_color", "#B4BDCB"),
        podium_size=tuple(env_cfg.get("podium_size", (2.2, 2.2, 0.25))),
        geometry_grid=env_cfg.get("geometry_grid"),
    )

    for idx, prop in enumerate(spec.get("props", [])):
        br.add_prop(
            kind=str(prop.get("kind", "box")),
            name=str(prop.get("name", f"Prop_{idx+1}")),
            location=tuple(prop.get("location", (0.0, 0.0, 0.0))),
            rotation_z_deg=float(prop.get("rotation_z_deg", 0.0)),
            size=tuple(prop.get("size", (1.0, 1.0, 1.0))),
            color=prop.get("color", "#DDE1E8"),
        )

    characters = [dict(ch) for ch in spec.get("characters", [])]
    # Hard guardrail: multi-character scenes must never share the same/near-identical color
    reassigned = br.ensure_distinct_character_colors(characters)
    for actor_name, old_c, new_c in reassigned:
        print(
            f"COLOR_GUARDRAIL: reassigned {actor_name} from {old_c!r} to {new_c!r} "
            "(multi-character scenes require distinct colors to avoid Seedance clone confusion)"
        )

    rigs = {}
    for idx, ch in enumerate(characters):
        name = str(ch.get("name", f"Actor_{idx+1}"))
        rig = br.create_blocky_character(
            name=name,
            height_m=float(ch.get("height_m", 1.75)),
            color=ch.get("color", "white"),
            accent_color=ch.get("accent_color"),
            joint_color=ch.get("joint_color", "#1B1E26"),
            location=tuple(ch.get("location", (0.0, 0.0, 0.0))),
            facing_deg=float(ch.get("facing_deg", 0.0)),
        )
        rigs[name] = rig

        # Apply preset motion if specified
        motion = ch.get("motion")
        if isinstance(motion, str):
            motion = {"type": motion}
        if isinstance(motion, dict):
            mtype = str(motion.get("type", "idle")).lower()
            raw_m_start = motion.get("start_frame")
            raw_m_end = motion.get("end_frame")
            m_start = (
                _scale_frame_if_needed(int(raw_m_start), json_fps, fps, end_frame)
                if raw_m_start is not None
                else start_frame
            )
            m_end = (
                _scale_frame_if_needed(int(raw_m_end), json_fps, fps, end_frame)
                if raw_m_end is not None
                else end_frame
            )
            if mtype == "walk":
                br.animate_walk(
                    rig,
                    m_start,
                    m_end,
                    fps=fps,
                    speed_mps=motion.get("speed_mps"),
                    step_hz=float(motion.get("step_hz", 1.65)),
                    stride_deg=float(motion.get("stride_deg", 28.0)),
                    arm_swing_deg=float(motion.get("arm_swing_deg", 24.0)),
                    in_place=bool(motion.get("in_place", False)),
                )
            elif mtype == "run":
                br.animate_walk(
                    rig,
                    m_start,
                    m_end,
                    fps=fps,
                    speed_mps=motion.get("speed_mps", 2.4),
                    step_hz=float(motion.get("step_hz", 2.4)),
                    stride_deg=float(motion.get("stride_deg", 40.0)),
                    arm_swing_deg=float(motion.get("arm_swing_deg", 42.0)),
                    in_place=bool(motion.get("in_place", False)),
                )
            elif mtype == "idle":
                br.animate_idle(
                    rig,
                    m_start,
                    m_end,
                    fps=fps,
                    head_look_deg=float(motion.get("head_look_deg", 12.0)),
                )
            elif mtype == "wave":
                br.animate_wave(
                    rig,
                    m_start,
                    m_end,
                    fps=fps,
                    hand=str(motion.get("hand", "R")),
                )
            elif mtype == "point":
                br.animate_point(
                    rig,
                    m_start,
                    m_end,
                    hand=str(motion.get("hand", "R")),
                )
            elif mtype == "turn":
                br.animate_turn(
                    rig,
                    m_start,
                    m_end,
                    turn_deg=float(motion.get("turn_deg", 90.0)),
                )
            elif mtype == "sit":
                br.animate_sit(
                    rig,
                    m_start,
                    m_end,
                    seat_height_m=motion.get("seat_height_m"),
                    head_look_deg=float(motion.get("head_look_deg", 10.0)),
                )

        # Optional custom pose keyframes (can override or supplement presets)
        for kf in ch.get("keyframes", []):
            kf_copy = dict(kf)
            frame = _scale_frame_if_needed(int(kf_copy.pop("frame")), json_fps, fps, end_frame)
            if "root_loc" in kf_copy:
                kf_copy["root_loc"] = tuple(kf_copy["root_loc"])
            br.pose_character(rig, frame, **kf_copy)

    cam_cfg = spec.get("camera", {})
    br.setup_camera(
        start_pos=tuple(cam_cfg.get("start_pos", (3.2, -3.6, 1.55))),
        start_target=tuple(cam_cfg.get("start_target", (0.0, 0.5, 0.95))),
        end_pos=tuple(cam_cfg["end_pos"]) if "end_pos" in cam_cfg else None,
        end_target=tuple(cam_cfg["end_target"]) if "end_target" in cam_cfg else None,
        lens_mm=float(cam_cfg.get("lens_mm", 50.0)),
        start_frame=start_frame,
        end_frame=end_frame,
        orbit_deg=float(cam_cfg.get("orbit_deg", 0.0)),
    )

    return start_frame, end_frame


def main() -> None:
    args = parse_args()
    with open(args.spec, "r", encoding="utf-8") as fh:
        spec = json.load(fh)

    cli_overrides = {
        "preset": args.preset,
        "engine": args.engine,
        "resolution": args.resolution,
        "fps": args.fps,
        "samples": args.samples,
        "denoise": args.denoise,
        "ffmpeg_preset": args.ffmpeg_preset,
    }
    start_frame, end_frame = build_from_spec(spec, cli_overrides=cli_overrides)

    if args.save_blend:
        blend_abs = br.save_blend(args.save_blend, camera_view=True)
        print("SAVED_BLEND:", blend_abs)

    if args.preview_dir:
        mid_frame = (start_frame + end_frame) // 2
        paths = br.render_preview_frames(args.preview_dir, [start_frame, mid_frame, end_frame])
        for p in paths:
            print("PREVIEW_PNG:", p)

    if not args.previews_only:
        mp4_path = br.render_mp4(args.output)
        print("RENDERED_MP4:", mp4_path)


if __name__ == "__main__":
    main()
