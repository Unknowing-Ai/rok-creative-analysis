#!/usr/bin/env python3
"""
视频广告素材抽帧脚本 — 三类素材分析专用
用法: python3 extract_frames.py <video_path> [--output-dir OUTPUT_DIR] [--fps 1] [--width 600] [--mode 3d|live]

--mode 3d:   每秒1帧（CG/3D动画素材，强制要求）
--mode live: 最低10帧（真人实拍素材）
"""
import cv2, os, argparse

def extract_frames(video_path, output_dir, fps, width, mode):
    if not os.path.exists(video_path):
        print(f"Error: video not found: {video_path}")
        return
    os.makedirs(output_dir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    video_fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = total_frames / video_fps
    print(f"Video: {video_path}")
    print(f"FPS: {video_fps}, Total frames: {total_frames}, Duration: {duration:.1f}s")
    print(f"Mode: {mode}, Output: {output_dir}")
    if mode == "3d":
        frame_positions = range(0, int(duration) + 1)
        print(f"Extracting {len(frame_positions)} frames (1fps for 3D/CG)")
    else:
        num_frames = max(10, int(duration / 6))
        frame_positions = [int(i * duration / num_frames) for i in range(num_frames)]
        print(f"Extracting {len(frame_positions)} frames (min 10 for live action)")
    extracted = 0
    for sec in frame_positions:
        if mode == "3d":
            frame_pos = int(sec * video_fps)
        else:
            frame_pos = int(sec * video_fps)
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_pos)
        ret, frame = cap.read()
        if ret:
            height, w = frame.shape[:2]
            new_width = width
            new_height = int(height * (new_width / w))
            resized = cv2.resize(frame, (new_width, new_height))
            out_path = os.path.join(output_dir, f"frame_{sec:03d}.jpg")
            cv2.imwrite(out_path, resized)
            extracted += 1
    cap.release()
    print(f"Done: {extracted} frames saved to {output_dir}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extract frames for 3-type creative analysis")
    parser.add_argument("video_path", help="Path to video file")
    parser.add_argument("--output-dir", default="workspace/frames", help="Output directory")
    parser.add_argument("--fps", type=float, default=1)
    parser.add_argument("--width", type=int, default=600)
    parser.add_argument("--mode", choices=["3d", "live"], default="3d")
    args = parser.parse_args()
    extract_frames(args.video_path, args.output_dir, args.fps, args.width, args.mode)
