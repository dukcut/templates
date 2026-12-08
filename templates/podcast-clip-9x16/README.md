# Podcast Vertical Clip (9:16)

1080x1920 vertical audiogram / podcast highlight template for YouTube Shorts, Instagram Reels, and TikTok.

## Next steps after `use`

1. Add your audio file as an asset and place it on a new `audio` track — the `spectrum` visualizer listens to the mix automatically.
2. Transcribe and generate word-by-word captions:
   ```sh
   dukcut transcribe media/clip.mp3
   dukcut subtitles project.json --words --use podcast_captions --y 0.45
   ```
3. Pair with `lower-third-clean` (`dukcut templates add lower-third-clean project.json`) to credit guests on screen.
