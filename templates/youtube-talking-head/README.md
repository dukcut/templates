# YouTube Talking Head

16:9 starter project (1920x1080 @ 30fps, `-14` LUFS) for tutorials, commentary, and devlogs, with a built-in `vertical` (9:16) variant.

## Recommended combinations

- Add a reusable lower third: `--with lower-third-clean`
- Add a warm cinematic color grade: `--with look-cinematic-warm`
- Prepend an opener or append a subscribe card: `--append outro-cta`

## Next steps after `use`

1. Replace `placeholder_footage` on track `video` with your recorded footage asset.
2. Transcribe your footage (`dukcut transcribe`) and add captions with `dukcut subtitles project.json --words --use captions`.
3. Render 16:9 normally or 9:16 with `--variant vertical`.
