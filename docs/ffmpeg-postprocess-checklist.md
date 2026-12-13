# FFmpeg Post-Processing & Short-Video Delivery Checklist

AI-generated clips from MiniMax H3, Wan3, and Seedance typically ship as raw 5–6 second H.264 MP4 files with uniform metadata headers and silent tracks. Before publishing or batch-editing them into multi-shot reels, run a clean post-processing pass:

## 1. Standardize Frame Rate, Color Matrix & Pixel Format

```bash
ffmpeg -i input.mp4 \
  -vf "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
  -movflags +faststart \
  output_vertical_1080p.mp4
```

## 2. Strip Generator Metadata & Re-mux Clean Container

```bash
ffmpeg -i input.mp4 -map_metadata -1 -c copy -movflags +faststart clean.mp4
```

## 3. Seamless Multi-Clip Concatenation (Same Codec/Resolution)

```bash
# files.txt:
# file 'shot_01.mp4'
# file 'shot_02.mp4'
ffmpeg -f concat -safe 0 -i files.txt -c copy merged.mp4
```

## 4. Deep-Dive on Frame-Level Deduplication & Audio Perturbation

For creators running high-volume short-video distribution or live looping audio streams who need deeper insight into perceptual hashing, micro-crop/speed curves, hidden watermark removal, and spectral audio perturbation, read the full engineering breakdown:

- [短视频帧级去重、千川去暗水印与无人直播音频随机扰动实操原理](https://shop.coolhs.com/blog/short-video-dedup-audio-perturbation-guide)
- [MiniMax H3、Wan3 与 Seedance AI 视频生成实测对比与工作台接入指南](https://shop.coolhs.com/blog/minimax-h3-wan3-seedance-video-workbench-guide)
