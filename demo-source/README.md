# Growth Kit demo (source of public/demo.mp4)

`index.html` is the interactive MG Synergy Growth Kit demo that the homepage video is recorded from.

To re-record after changes:
1. `cd demo-source && python3 -m http.server 4600`
2. `python3 record_demo.py` (Playwright, 1280x800) → WebM in /tmp/rec
3. Encode to `public/demo.mp4` with H.264 and the 'Little Tricks' music track (GreenRocketAudio), and grab a poster frame for `public/demo-poster.jpg`.
