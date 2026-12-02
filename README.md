# PromptRewriters

A few custom nodes so I can call the rewriter directly from ComfyUI

## Quickstart

1. Install [ComfyUI](https://docs.comfy.org/get_started).
1. Install [ComfyUI-Manager](https://github.com/ltdrdata/ComfyUI-Manager)
1. Look up this extension in ComfyUI-Manager. If you are installing manually, clone this repository under `ComfyUI/custom_nodes`.
1. Restart ComfyUI.

# Features

- Two dedicated nodes for prompting MiniMax H3; One is text-to-video, and the other is the full reference version
- Using a local LLM via llama server is recommended, but it should work with most LLMs
- Optional start and end notes for easily adding to the system prompt (useful for adding things that you would want in one workflow but not another). The start one goes right after the generic "You are an expert AI video prompting assistant." line, and the end one goes... at the end.
- Both nodes accept an optional `api_key` (sent as a Bearer token) and `model` (exact model name, for gated endpoints), so secured/hosted OpenAI-compatible servers work too
- Each node ships help documentation (available in the node library's help panel) covering all inputs and outputs
