# Goose with GMI Cloud

In Goose settings, add a custom OpenAI-compatible chat provider. Set API URL to https://api.gmi-serving.com/v1 and model to deepseek-ai/DeepSeek-V4-Flash-0731. Enter your GMI key in the credential field. A model request uses credits.

Create an empty project. Put only check.py there. In a new session ask: Create frames.py with a seconds(frames, fps) function returning elapsed seconds for positive fps. Do not change check.py. Review the change, then run python check.py locally. Expected output: 3 checks passed. The included frames.py is a reference solution. Keep it outside the exercise folder until after the test.

Tested locally against the reference solution. Goose tool use and provider connectivity remain unverified.

https://goose-docs.ai/docs/getting-started/providers/

## Reproduce the local check

This independent exercise accompanies my GMI Cloud Ambassador tutorial. It does not establish a working Goose integration. To check the reference implementation without any API calls, run this from the repository root with Python 3.

```sh
python check.py
```

At 24 fps the expected durations for 48, 0 and 12 frames are 2, 0 and 0.5 seconds. The last case catches accidental integer division. For an agent exercise, copy only check.py into a separate folder as described above.

[DeepSeek V4 Flash on GMI Cloud](https://docs.gmicloud.ai/model-quickstarts/text/deepseek-ai-deepseek-v4-flash-0731)
