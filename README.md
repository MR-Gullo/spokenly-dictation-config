# My Hex dictation setup for Mac

I hold down Fn, dictate and let go. I use [Hex](https://github.com/anomalyco/hex) with Cohere Transcribe 2 Nano, its built-in cleanup and five phrase replacements. I teach physics and write slides in LaTeX Beamer. I also occasionally need to type *latex gloves*.

[See the settings and replacements](hex/profile.json) · [Compare your settings](#compare-your-settings) · [Earlier Spokenly setup](SPOKENLY.md)

## Set it up

1. In Hex, select **Cohere Transcribe 2 Nano** and **English**. My model identifier is `cohere_transcribe_2_nano`.
2. Choose **Fn** for hold-to-dictate if that key is free on your Mac. Turn on **Clean up what I say**. I leave the extra AI post-processing step off and have no custom transformations in the default mode.
3. Set vocabulary boost to **Normal**. Four terms from my vocabulary are `LaTeX`, `Qwen`, `FUTO` and `Codex`. Add only the ones you use.
4. In the default dictation mode, add any of these replacements you find useful. Check for an existing match first.

| Recognized phrase | Replacement |
| --- | --- |
| `latex beamer` | `LaTeX Beamer` |
| `spawn two sub agents` | `spawn two subagents` |
| `sub agents in parallel` | `subagents in parallel` |
| `Quinn model` | `Qwen model` |
| `OpenClaude.md` | `Open CLAUDE.md` |

Try `latex Beamer` and `latex gloves` in the output preview. The first should become `LaTeX Beamer`. The second should stay lowercase. If you often talk about someone named Quinn, you might want to skip that rule.

## Compare your settings

From the repository root, with Python 3 and the Hex CLI available, run

```sh
python3 hex/check.py
```

The checker reads the local settings and reports whether the five settings and five phrase rules match. A **review** result means the phrase has a different replacement or more than one matching rule. It leaves your settings alone and never displays your own values. Check vocabulary and optional processing separately in Hex.

The [JSON profile](hex/profile.json) is a reference. **Do not overwrite your Hex settings file with it.** It contains a selected set of fields and a short technical vocabulary sample. My recordings, dictation history, personal vocabulary and app-specific settings stay on my Mac.

Checked on macOS with Hex `0.0.0-dev-2225` on 14 December 2026.

## Coming from Spokenly?

I kept the [original Spokenly guide](SPOKENLY.md) and left the scripts at their original paths. The repository URL still says Spokenly so existing links keep working. You can skip those scripts and the API setup for this Hex profile.

## License

MIT
