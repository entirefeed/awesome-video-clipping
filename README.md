# Awesome Video Clipping

Open-source tools for turning long videos, such as podcast episodes and interviews, into short vertical clips. The list follows the steps of the job: get the recording, transcribe it, find the moment, cut it, reframe it to 9:16, add captions and clean up the audio. Each entry says what the tool does and where it falls short, with its licence, stars and last push. A tested guide and three small scripts for clipping a podcast with free tools come with the list.

Maintained by [EntireFeed](https://entirefeed.com), which makes and posts short-form videos for brands on TikTok and Instagram.

## What is in this list, and what is not

**In:** open-source tools for each step of clipping a recording you own or have permission to use, and open-source apps that do all the steps in one place.

**Not in:** tools built to re-upload other people's videos, to hide that a video is a re-upload, to post unattended to many accounts, or to fake views or engagement. Also left out: archived repositories, repositories with no push for a year, and closed products with no open-source part. The ones we checked and left out are listed under [Left out](#left-out) with the reason.

## Contents

- [The list](#the-list)
  - [Get the recording](#get-the-recording)
  - [Transcribe with word timings](#transcribe-with-word-timings)
  - [Label who is speaking](#label-who-is-speaking)
  - [Cut silence and find scenes](#cut-silence-and-find-scenes)
  - [Cut and edit](#cut-and-edit)
  - [Reframe to vertical](#reframe-to-vertical)
  - [Captions](#captions)
  - [Clean up the audio](#clean-up-the-audio)
  - [All the steps in one app](#all-the-steps-in-one-app)
- [Clip a podcast with free tools](#clip-a-podcast-with-free-tools)
- [Where clips go wrong](#where-clips-go-wrong)
- [Left out](#left-out)
- [Reading](#reading)
- [Contributing](#contributing)
- [Licence](#licence)

## The list

Stars and last push were read from the GitHub API on **11 December 2026**. "Last push" is the date of the newest push to any branch. A licence marked with * is read from the repository's licence file, because GitHub does not report it as a standard licence.

What we ran for this list: FFmpeg, faster-whisper and yt-dlp, in the guide below. The other entries are described from their documentation and repository data. If a description is wrong, please open an issue.

### Get the recording

Start from your own export if you have it. It is sharper than any copy downloaded back from a platform. For a video you uploaded to YouTube, [YouTube Studio lets you download it](https://support.google.com/youtube/answer/56100).

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Downloads video and audio from YouTube and many other sites, or from a direct file link. Its README says full YouTube support also needs its yt-dlp-ejs package and a JavaScript runtime such as Deno. A site's terms still apply to what you download. | Unlicense | 214.6k | 2026-12-10 |

### Transcribe with word timings

Word timings are what let you cut on a word boundary and time captions to the speech.

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [openai/whisper](https://github.com/openai/whisper) | The original Whisper speech-recognition models and Python package; transcribes and translates speech in many languages. The other transcription tools here build on it, and most run faster on a CPU. | MIT | 114.5k | 2026-08-31 |
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Whisper rebuilt on CTranslate2, with word timestamps and a voice filter built in. Its README reports up to 4 times the speed of openai/whisper at the same accuracy. A Python library, not an app; version 1.2.1 needs PyAV older than 19 until the next release. | MIT | 27.4k | 2026-11-25 |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Whisper in C and C++ with no Python, for CPUs, Apple Silicon and phones. You download a model file and build it yourself. | MIT | 56.1k | 2026-12-10 |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | Adds word timestamps by forced alignment and speaker labels on top of Whisper. Speaker labels need a Hugging Face token and accepting the model's terms. | BSD-2-Clause | 26.7k | 2026-11-21 |
| [Softcatala/whisper-ctranslate2](https://github.com/Softcatala/whisper-ctranslate2) | A command line with the same options as openai/whisper, running on faster-whisper. Gives you SRT files from the terminal without writing code; no editing interface. | MIT | 1.4k | 2026-11-22 |

### Label who is speaking

You need speaker labels when a clip should follow one guest, or when captions should say who is talking.

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) | Finds who spoke when (speaker diarization), which matters for interviews and panels. The pretrained models need a Hugging Face token and accepting their terms, and long episodes are slow without a GPU. | MIT | 10.9k | 2026-12-03 |
| [MahmoudAshraf97/whisper-diarization](https://github.com/MahmoudAshraf97/whisper-diarization) | Joins Whisper transcripts with speaker labels from NVIDIA NeMo, so each line says who said it. Its README says the Whisper and NeMo settings are written into the code, not set by options. | BSD-2-Clause | 5.7k | 2026-08-15 |

### Cut silence and find scenes

These tools remove dead air or find the camera changes. Choosing the moment worth clipping is still a human call, or the job of the all-in-one apps below.

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | Cuts silent or still stretches out of a recording, with a margin you set, and can export a timeline to Premiere, Resolve and other editors. It removes dead air; it does not judge which moment makes a good clip. | Unlicense | 6.4k | 2026-12-08 |
| [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | Finds camera cuts and scene changes and can split a video at them. Useful for multi-camera shows; a one-camera recording has few scenes to find. | BSD-3-Clause | 5.8k | 2026-12-05 |

### Cut and edit

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | The command-line tool most entries here call underneath: cut, crop, scale, burn captions and set loudness. No interface, and the options take time to learn. This GitHub repository is a mirror. | LGPL-2.1+, some parts GPL* | 69.2k | 2026-12-11 |
| [mifi/lossless-cut](https://github.com/mifi/lossless-cut) | Desktop app that trims long recordings in seconds because it does not re-encode. Cuts without re-encoding land on keyframes, so an exact start can be a fraction of a second off. | GPL-2.0 | 46.9k | 2026-12-09 |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | Python library for cutting, joining and adding text to video from code. Slower than calling FFmpeg directly on long files. | MIT | 15.3k | 2026-08-26 |
| [mltframework/shotcut](https://github.com/mltframework/shotcut) | Desktop editor for Windows, macOS and Linux with a timeline, filters and export presets. You edit by hand. | GPL-3.0 | 15.9k | 2026-12-09 |
| [KDE/kdenlive](https://github.com/KDE/kdenlive) | KDE's desktop editor, on the same MLT engine as Shotcut. This GitHub repository is a mirror; issues and patches go to KDE's own GitLab. | GPL-3.0 | 6.3k | 2026-12-11 |
| [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) | Desktop editor for Windows, macOS and Linux with a simple timeline. You edit by hand. | GPL-3.0* | 6.9k | 2026-12-10 |
| [Augani/openreel-video](https://github.com/Augani/openreel-video) | Editor that runs in the browser or as a desktop app, with captions, audio mixing and an optional AI assistant that uses your own model keys. Young: created in January 2026. | MIT | 6.8k | 2026-11-30 |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | Builds videos from React code, which suits templated clips such as captioned quotes. Free for individuals, non-profits and companies of up to 3 employees; larger companies need a paid company licence. | Remotion License* | 78.9k | 2026-12-10 |

### Reframe to vertical

A centre crop works when the speaker sits still in the middle. These tools move the crop to follow a person.

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | Google's on-device machine-learning toolkit. Its AutoFlip example crops landscape video to portrait by following faces and objects, but it is built from source with Bazel and its README says it only works with OpenCV 3. | Apache-2.0 | 38.1k | 2026-12-11 |
| [AhmedHisham1/pyautoflip](https://github.com/AhmedHisham1/pyautoflip) | A Python take on AutoFlip that installs with pip and reframes to 9:16, splitting the screen when two people are too far apart. A small project with few users so far. | MIT | 24 | 2026-11-15 |
| [KazKozDev/auto-vertical-reframe](https://github.com/KazKozDev/auto-vertical-reframe) | Command line that turns horizontal footage into 1080 by 1920 video and keeps the subject in frame, with a talking-head preset and no API keys. A small project, created in April 2026. | MIT | 30 | 2026-10-04 |

### Captions

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | Desktop subtitle editor for Windows, macOS and Linux: fix timing, edit text and convert between formats. It edits caption files; burning them into the video is a separate step. | MIT | 15.3k | 2026-12-11 |
| [TypesettingTools/Aegisub](https://github.com/TypesettingTools/Aegisub) | Subtitle editor for the ASS format, which allows styled, positioned and animated captions. Made for detailed typesetting, so it is slow for quick captions. | BSD-3-Clause* | 2.1k | 2026-12-08 |
| [libass/libass](https://github.com/libass/libass) | The library that draws ASS and SRT captions inside FFmpeg, mpv and other players; FFmpeg's subtitles filter uses it to burn captions in. You use it through those tools. | ISC | 1.2k | 2026-12-08 |

### Clean up the audio

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [Rikorose/DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | Removes background noise from speech, with a command-line binary and a plugin for live microphones. It removes noise; it does not set loudness. | Apache-2.0 or MIT* | 5.2k | 2026-11-06 |
| [adefossez/demucs](https://github.com/adefossez/demucs) | Splits a recording into vocals, drums, bass and other parts, so you can lower music under a voice. This is the version its author maintains; the original repository at Meta is archived. | MIT | 3.7k | 2026-10-26 |
| [slhck/ffmpeg-normalize](https://github.com/slhck/ffmpeg-normalize) | Brings audio to a loudness target with FFmpeg's loudnorm, two passes by default, for one file or a batch. It has a podcast preset. Command line only. | MIT* | 1.6k | 2026-12-07 |

### All the steps in one app

These apps transcribe, pick moments, reframe and caption in one place. Most send the transcript to a language model to choose the moments, so check which model each one calls and who pays for it before you run a long episode through it.

| Tool | What it does | Licence | Stars | Last push |
|---|---|---|---|---|
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | Desktop app, command line and Docker web app that finds highlights in a long video, cuts and frames them on your computer. The analysis step needs a model: a cloud provider billed by use, or a local one through Ollama or LM Studio. It can also post clips to your own Bilibili account or through Upload-Post, a third-party upload service. The main README is Chinese, with an English README. | MIT | 23.8k | 2026-12-11 |
| [mutonby/openshorts](https://github.com/mutonby/openshorts) | Self-hosted web app that picks moments with Gemini, follows faces to reframe to 9:16 and adds word-timed captions. It calls Gemini's API by default and can use a local model instead. Posting and scheduled uploads go through a third-party upload service that charges by use after 10 free uploads a month, and the developer sells a hosted version. | MIT | 10.4k | 2026-12-10 |
| [Orkas-AI/Orkas](https://github.com/Orkas-AI/Orkas) | VideoStudio in the Orkas desktop app transcribes supplied recordings, proposes highlight cuts for review, and exports reframed clips with captions. Local transcription and rendering use files on your machine; if you select a hosted model, the material sent for analysis goes to that service and model use can incur charges. | MIT | 7.4k | 2026-12-15 |
| [modelscope/FunClip](https://github.com/modelscope/FunClip) | Local web app and command line that transcribes a video with FunASR speech models, then cuts the parts whose text or speaker you pick and can burn in subtitles. The models are for Mandarin first; `-l en` loads an English model. Picking moments with a language model is optional and sends the transcript to the API you choose. It does not reframe to vertical. | MIT | 6.7k | 2026-12-08 |
| [Anil-matcha/AI-Youtube-Shorts-Generator](https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator) | Command line that turns a long YouTube video into vertical shorts with face-tracked crops. By default it runs on a paid hosted API; its local mode uses yt-dlp, faster-whisper and FFmpeg plus an OpenAI or Gemini key. | MIT | 6.8k | 2026-12-08 |
| [nmbrthirteen/podcli](https://github.com/nmbrthirteen/podcli) | Podcast clipper that finds moments, reframes to vertical with speaker tracking and adds captions. Clip scoring uses a Claude or Codex login or an Anthropic API key, with simple rules as the fallback; speaker tracking needs an AssemblyAI key or a Hugging Face token. If you sign in to the developer's podcli Pro service, the transcript goes there for scoring instead. | AGPL-3.0 | 101 | 2026-12-05 |
| [tryvinci/vinci-clips](https://github.com/tryvinci/vinci-clips) | Self-hosted web app that transcribes a video with speaker labels, suggests clips and reframes them. Transcription and clip choice both go to Google's Gemini API, so you need a key. | AGPL-3.0* | 171 | 2026-11-04 |
| [Shaarav4795/ClippedAI](https://github.com/Shaarav4795/ClippedAI) | Python tool that finds moments in a long video and cuts vertical clips with captions. Needs Hugging Face and Groq keys and 8 GB of RAM or more, and its licence (CC BY-NC 4.0) forbids commercial use. | CC BY-NC 4.0* | 265 | 2026-09-04 |

## Clip a podcast with free tools

The [guide in docs/clip-a-podcast.md](docs/clip-a-podcast.md) turns a landscape recording into a captioned 9:16 clip with FFmpeg, faster-whisper and the three scripts in [scripts/](scripts). Everything runs on your computer and nothing is uploaded. The short version, from a recording called `episode.mp4`:

```bash
# 1. Transcribe with word timings (downloads a 480 MB model on the first run)
uv run scripts/transcribe.py episode.mp4

# 2. Give a rough start and end; get clean cut points and the clip's captions
python3 scripts/clip_plan.py episode.words.tsv 3 7 --srt clip.srt

# 3. Cut, crop to 9:16, burn the captions and even out the loudness
scripts/make_clip.sh episode.mp4 3.110 10.760 clip.srt clip.mp4
```

Step 2 prints the clean start and end (here 3.110 and 10.760 seconds) that go into step 3. You need FFmpeg with libass, Python 3.9 or later, and [uv](https://docs.astral.sh/uv/getting-started/installation/) or pip. The guide shows how to make a test recording if you do not have one at hand.

## Where clips go wrong

- **The end cuts the speaker off.** A clip that stops mid-word, or on an open mouth, looks broken. End at a real pause after the sentence, and listen to the last second before you post. `clip_plan.py` moves your end to the next pause and prints the words just before and after the cut.
- **The start lands mid-word.** Begin just before the first word. Cutting without re-encoding snaps to keyframes and can miss by a fraction of a second; `make_clip.sh` re-encodes, so the cut lands on the frame you asked for.
- **The picture goes soft.** A 9:16 crop from a 1080p recording is 606 pixels wide, and it is enlarged to fill a 1080 by 1920 frame. Crop at the full height, never tighter, and use a 4K recording when you have one: its crop is 1214 by 2160, so the output is reduced, not enlarged.
- **Captions sit under the app's buttons.** The bottom of a vertical video is where apps show the caption text and buttons. Keep burned-in captions above that area.
- **Loudness jumps between clips.** Set every clip to the same loudness target. The script uses -14 LUFS; change it to your own target.
- **Rights.** Clip recordings you own or have permission to use, and follow the rules of the platform you post to.

## Left out

We read these repositories through the GitHub API on 20 November 2026 and did not list them:

- `jianfch/stable-ts`, `facebookresearch/demucs` and `FeelTrainCoop/shortcut`: archived.
- `m1guelpf/auto-subtitle`, `unconv/captacity`, `resemble-ai/resemble-enhance` and `zhouxiaoka/autoclip_mvp`: no push for close to a year or more.
- `xiph/rnnoise`: last push in February 2025.
- `alexfazio/viral-clips-crew`: its README describes it as a demonstration.
- `SamurAIGPT/ai-clipping-generator`: a starter for selling a clipping service on a paid hosted API, not a tool you run on your own.
- Clippers that watch a channel and post clips from it without a person checking them, and tools that alter copies of a clip so many accounts can post it without being matched. Those are out of scope for this list.

## Reading

- [Do podcast clips grow your podcast?](https://entirefeed.com/tutorials/do-podcast-clips-grow-your-podcast) (EntireFeed, 2026). Views of 2.47 million public #podcast TikTok posts, and how to measure whether clips bring listeners.
- [Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356) (Radford and others, 2022). The Whisper paper.
- [FFmpeg filters documentation](https://ffmpeg.org/ffmpeg-filters.html). The reference for `crop`, `scale`, `subtitles` and `loudnorm`, the four filters the clip script uses.
- [Download YouTube videos that you've uploaded](https://support.google.com/youtube/answer/56100) (YouTube Help). How to get your own uploads back.

## Contributing

Additions and corrections are welcome. The rules are in [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md): the tool must be open source, it must fit the scope above, and the description must say what the tool does and where it falls short. That file also has the command that refreshes the stars and dates.

## Licence

The list, the guide and the scripts are released under [CC0 1.0](LICENSE). Use them however you like.

---

To cut or caption a single clip without installing anything, EntireFeed has two free tools that run in the browser and keep the file on your device: [cut a clip](https://entirefeed.com/tools/cut-clip) and [add captions](https://entirefeed.com/tools/auto-caption).
