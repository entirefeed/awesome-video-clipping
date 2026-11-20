# How to clip a podcast with free tools

This guide turns a landscape podcast recording into a vertical 9:16 clip with captions burned in and even loudness. It uses FFmpeg, faster-whisper and the three scripts in this repository's `scripts` folder. Everything runs on your own computer, and nothing is uploaded anywhere.

We ran every command below on 20 November 2026 on Ubuntu 24.04 with FFmpeg 6.1.1, Python 3.12, uv 0.11 and yt-dlp 2026.08.19. The outputs shown are the ones we got.

## What you need

- **FFmpeg built with libass**, which draws the captions. Most builds have it. Check with:

  ```bash
  ffmpeg -hide_banner -filters | grep -E " (subtitles|loudnorm) "
  ```

  Both filters should be listed. Downloads for every system are on [ffmpeg.org](https://ffmpeg.org/download.html).
- **Python 3.9 or later.**
- **[uv](https://docs.astral.sh/uv/getting-started/installation/)**, which installs what `transcribe.py` needs the first time you run it. Without uv, use pip as shown in step 2.

Run the commands from the folder of this repository, where the `scripts` folder is.

## Step 0. Make a test recording (optional)

No recording at hand? This makes an 11-second landscape test video from a public-domain sample: President Kennedy's 1961 inaugural address, as shipped with whisper.cpp.

```bash
yt-dlp -o "jfk.%(ext)s" "https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav"
ffmpeg -hide_banner -loglevel error -f lavfi -i testsrc2=size=1920x1080:rate=30 -i jfk.wav -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 160k episode.mp4
```

You now have `episode.mp4`, a 1920 by 1080 test pattern with the speech on it. The rest of the guide uses this file.

## Step 1. Start from the best copy you have

Use the export from your recording or editing tool if you can. A copy downloaded back from a platform has been compressed again and is softer. For a video you uploaded to YouTube, [YouTube Studio lets you download it](https://support.google.com/youtube/answer/56100). For a file on your own site or podcast host, yt-dlp fetches it from the link, as in step 0.

Clip recordings you own or have permission to use.

## Step 2. Transcribe with word timings

```bash
uv run scripts/transcribe.py episode.mp4
```

```text
language en, 22 words, speech ends at 10.36 s
wrote episode.words.tsv and episode.srt
```

The first run downloads the "small" Whisper model, about 480 MB. Use `--model medium` for difficult audio (slower), or `--language en` to skip language detection.

Without uv:

```bash
python3 -m pip install faster-whisper "av<19"
python3 scripts/transcribe.py episode.mp4
```

The `av<19` pin is needed because faster-whisper 1.2.1, the current release, does not work with PyAV 19. The fix is merged and waits for the next release ([issue 1589](https://github.com/SYSTRAN/faster-whisper/issues/1589)).

Two files come out:

- `episode.words.tsv` has one line per word: start in seconds, end in seconds, the word.
- `episode.srt` has captions for the whole recording. Open it in any text editor or subtitle editor to read the episode quickly.

Check that "speech ends at" is close to the end of the recording. If it ends much earlier, the last part was not transcribed; run that part again on its own.

## Step 3. Find the moment

Read `episode.srt`, or search the words file for a phrase you remember:

```bash
grep -n -i "country" episode.words.tsv
```

```text
10:5.780	6.280	country
22:9.940	10.360	country.
```

The first number after the line number is the time in seconds. Note a rough start and end for the clip. They do not need to be exact.

## Step 4. Get clean cut points

```bash
python3 scripts/clip_plan.py episode.words.tsv 3 7 --srt clip.srt
```

```text
start 3.110
end   10.760
length 7.65 s
last words kept: ...what you can do for your country.
next words cut:  (end of recording)
wrote clip.srt
```

The start moved to 0.15 seconds before the first word, "ask", so the clip does not open mid-word. The end you gave, 7 seconds, fell in the middle of the sentence with no pause, so the end moved on to the next real pause, which here is the end of the sentence. The script never runs more than 10 seconds past your end; change that with `--max-extra`. A pause is 0.5 seconds of silence by default; change it with `--pause`.

When the end lands on a pause, the script tells you what comes next, so you can check you did not cut a sentence short:

```bash
python3 scripts/clip_plan.py episode.words.tsv 0 1.5
```

```text
start 0.000
end   2.520
length 2.52 s
last words kept: ...And so my fellow Americans,
next words cut:  ask not what your country (after a 1.14 s pause)
```

`clip.srt` holds the captions for the clip only, timed from zero, at most four words a line. Fix any misheard word in it before step 5.

## Step 5. Cut, reframe, caption and level the clip

```bash
scripts/make_clip.sh episode.mp4 3.110 10.760 clip.srt clip.mp4
```

```text
wrote clip.mp4 (7.650 s)
```

One FFmpeg command does four things:

1. **Cuts** from the start to the end. The video is re-encoded, so the cut lands on the exact frame, not on the nearest keyframe.
2. **Crops to 9:16 at the full height** of the recording and scales to 1080 by 1920. From a 1080p recording the crop is 606 by 1080 pixels, so it is enlarged and a little soft. From a 4K recording the crop is 1214 by 2160, so it is reduced and stays sharp.
3. **Burns in the captions**: white, bold, with a black outline, placed above the bottom of the frame where apps show their own text and buttons. Change the `style` line in the script to restyle them. If Arial is not installed, a similar font is used.
4. **Sets the loudness** to -14 LUFS with FFmpeg's `loudnorm`. Change `I=-14` in the script for another target.

If the speaker sits off centre, give the position across the frame as a sixth argument, from 0 (left edge) to 1 (right edge):

```bash
scripts/make_clip.sh episode.mp4 3.110 10.760 clip.srt clip-left.mp4 0.3
```

When the speaker moves, a fixed crop is not enough. Use one of the reframing tools in the list.

## Step 6. Check the clip

```bash
ffprobe -v error -show_entries stream=codec_name,width,height:format=duration -of compact clip.mp4
ffmpeg -hide_banner -nostats -i clip.mp4 -af ebur128=framelog=quiet -f null - 2>&1 | grep "I:"
```

```text
stream|codec_name=h264|width=1080|height=1920
stream|codec_name=aac
format|duration=7.666667
    I:         -14.7 LUFS
```

The loudness is within 1 LU of the target. `loudnorm` in one pass lands close to the target, not on it; for an exact match, run [ffmpeg-normalize](https://github.com/slhck/ffmpeg-normalize), which uses two passes.

Then watch it with sound, all the way to the end. Check the first word, the last word, and that no caption covers a face.

## Many clips from one episode

Put one clip per line in a text file: a name, a rough start and a rough end.

```bash
cat > clips.txt <<'EOF'
opening 0 1.5
ask-not 3 7
EOF

while read -r name from to; do
  read -r start end < <(python3 scripts/clip_plan.py episode.words.tsv "$from" "$to" --srt "$name.srt" | awk '/^start/ {s = $2} /^end/ {e = $2} END {print s, e}')
  scripts/make_clip.sh episode.mp4 "$start" "$end" "$name.srt" "$name.mp4"
done < clips.txt
```

```text
wrote opening.mp4 (2.520 s)
wrote ask-not.mp4 (7.650 s)
```

Each clip gets its own captions file and video. Listen to every ending before you post: the script finds pauses, not finished thoughts.
