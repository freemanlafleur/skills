# Skills

## Social Tools

Paste a public link into your agent and ask it to save the video, transcribe the speech, or find a quote with a timestamp. These two skills work independently and share the same local speech models.

| Skill | Supported links | Default destination |
| --- | --- | --- |
| [x-video](x-video/SKILL.md) | X and Twitter posts, including posts with multiple videos | `~/Downloads/X/<post-id>/` |
| [yt-video](yt-video/SKILL.md) | YouTube videos, Shorts, share links and archived streams | `~/Downloads/YouTube/<video-id>/` |

### Install both for Codex

With Node.js and the [skills CLI](https://github.com/vercel-labs/skills), run this command on each computer.

```sh
npx --yes skills add freemanlafleur/skills --skill x-video yt-video --agent codex --global --yes
```

To install one skill, keep just its name after `--skill`. You can also give Codex the [X](https://github.com/freemanlafleur/skills/tree/main/x-video) or [YouTube](https://github.com/freemanlafleur/skills/tree/main/yt-video) folder URL and ask it to install that skill and its dependencies.

On macOS with Homebrew, install the tools and check both skills after the CLI install.

```sh
brew install python uv deno ffmpeg whisper.cpp
python3 ~/.agents/skills/x-video/scripts/xvideo --check
python3 ~/.agents/skills/yt-video/scripts/ytvideo --check
```

For other platforms, follow the setup instructions in each skill. The first transcription downloads about 575 MB of shared models. Both skills use yt-dlp without browser cookies and run speech recognition locally with Whisper. Private or login-required content may be unavailable.

### Try it

- “Download all the videos in this X post.”
- “Save this Short as an MP4 with subtitles.”
- “Get just the transcript of this YouTube interview and tell me when they discuss pricing.”

By default, each skill saves an MP4 plus a text transcript and timed SRT subtitles when it detects speech. Both support `--video-only`. YouTube also supports `--transcript-only` to avoid saving a large video. Check the recording before quoting a transcript verbatim.

Each skill has its own MIT license, covering [x-video](x-video/LICENSE) and [yt-video](yt-video/LICENSE) respectively.

## Other skills

- [Dependency sweep](dependency-sweep/SKILL.md)
- [Delusional prompting](t3-code/delusional-prompting/SKILL.md)
- [Second opinion](t3-code/second-opinion/SKILL.md)
