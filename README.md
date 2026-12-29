# Half a second with Goose and GMI Cloud

I am a GMI Cloud Ambassador. This is an independent example.

Can a coding agent pick the right division operator for a video timeline? For 48 frames at 24 fps both operators give 2. A 12-frame shot distinguishes them.

| Frames | True division | Floor division |
| --- | --- | --- |
| 48 | 2 s | 2 s |
| 0 | 0 s | 0 s |
| 12 | 0.5 s | 0 s |

## Reproduce the live run

Tested on Windows with Python 3.14 and Goose CLI 1.64.0. Use Python 3.10+ without optimization and a Python executable path without spaces. No pip dependencies.

1. Install the [Goose CLI](https://goose-docs.ai/docs/getting-started/installation/) and make sure `goose --version` works from your terminal.
2. In your local environment set GMI_API_KEY to a valid GMI Cloud key with access to DeepSeek V4 Flash 0731. Keep the key out of your prompt, scripts, recordings and commits.
3. From this repository run `python -X utf8 run_goose.py`. The live request uses GMI credits. The model may give a different response on another run.

The launcher uses Goose's OpenAI-compatible provider with host https://api.gmi-serving.com and path v1/chat/completions. The selected model is `deepseek-ai/DeepSeek-V4-Flash-0731`. No desktop provider is configured or modified. See [Goose providers](https://goose-docs.ai/docs/getting-started/providers/) and [GMI model details](https://docs.gmicloud.ai/model-quickstarts/text/deepseek-ai-deepseek-v4-flash-0731).

Goose runs without a saved session or user profile in a new temporary directory. The launcher copies the checks and the local MCP tool, leaving the reference solution behind. The model chooses one of two allowed expressions. The tool writes the function, runs the checks and reports the result. It cannot run arbitrary model-supplied code. The launcher verifies the file and reruns the original checks. Temporary files are discarded.

[Live run transcript](run-2026-12-29.txt) from December 29, 2026. Whitespace normalized. The 6.94 seconds refer to this run only.

## Offline checks

Run `python check.py` for the bundled reference implementation. Run `python -m unittest -v test_tool` for an offline comparison of both operators. Neither makes a model call. The earlier desktop guide covered the settings only. This follow-up tests the CLI path.
