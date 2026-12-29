# Cutroom · Clip names

A local clip-naming utility for editors using Goose CLI and DeepSeek V4 Flash on GMI Cloud. I am a GMI Cloud Ambassador. This is an independent example.

## Run locally

1. Install Python 3.10+ and the [Goose CLI](https://goose-docs.ai/docs/getting-started/installation/). Confirm `goose --version` works. Tested on Windows with Goose 1.64.0 and Edge.
2. Keep app.py and index.html together. Set GMI_API_KEY in your local environment. A PowerShell 7 example that keeps the key out of command history is below. Use a private terminal and never paste keys into scene notes.
3. Start the server from this directory. Open http://127.0.0.1:8794/ in a desktop browser. Ctrl+C stops it.

```powershell
$env:GMI_API_KEY = Read-Host "GMI key" -MaskInput
python app.py
```

When finished, close the terminal or clear the session variable with `Remove-Item Env:GMI_API_KEY`. No Python packages or external JavaScript libraries are needed.

## Try it

Choose up to eight short MP4 clips (200 MB total). Each new selection replaces the current batch. Click a preview to play or pause it. Add a short note beneath each preview, such as “umbrella flips inside out”. Click **Suggest names** once. Goose uses GMI credits. Review and edit the filenames, then choose **Download copies**. Extract cutroom-clips.zip into a new folder. Search copies filters the list in this app by suggested name. It doesn't search your disk.

The browser sends only the list of scene notes to the local server. Goose CLI sends a naming prompt and those notes to GMI using its OpenAI-compatible provider, in a temporary directory with no user profile or saved session. No clip data or source filenames are included in the prompt. Leave sensitive information out of your notes. Model access and network availability are required. The model never chooses a disk path. The browser builds the ZIP locally from the selected files.

Use a browser that can decode the MP4s. Suggestions can vary. If a request fails, check access to [the model](https://docs.gmicloud.ai/model-quickstarts/text/deepseek-ai-deepseek-v4-flash-0731) and the CLI installation. Very similar notes can produce duplicate labels, which are rejected. Revise notes before retrying. Each retry can consume credits.

## Tested example · December 29, 2026

| Note | Returned filename |
| --- | --- |
| woman slides down escalator | woman-slides-escalator.mp4 |
| umbrella flips inside out | umbrella-flips-inside-out.mp4 |
| pigeons gather in square | pigeons-gather-square.mp4 |

All three archived clips matched the original bytes. Searching for umbrella returned one item. The demo footage is not distributed with the code.
