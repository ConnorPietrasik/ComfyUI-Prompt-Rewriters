# H3 Ref2V Enhancer

Rewrites a prompt into MiniMax H3's reference-to-video format by sending it (along with any reference images) to an OpenAI-compatible chat completions endpoint. A local LLM (e.g. llama.cpp server) is recommended, but any compatible endpoint works. On failure, the node raises an error that includes the endpoint URL, the HTTP status (if any), and the server's response, so the cause is visible in ComfyUI's error log.

## Inputs

| Parameter        | Type   | Description                |
|------------------|--------|----------------------------|
| `initial_prompt` | STRING | Initial prompt to enhance  |
| `llm_url`        | STRING | OpenAI-compatible chat completions endpoint (default: `http://localhost:8080/v1/chat/completions`) |
| `ref_images`     | IMAGE  | Batch of reference images, sent to the LLM as image parts |
| `extra_start_note` | STRING | Note inserted at the start of the system prompt (right after the "You are an expert AI video prompting assistant." line) |
| `extra_end_note` | STRING | Note appended to the ADDITIONAL NOTES at the end of the system prompt |
| `api_key`        | STRING | Optional API key, sent to the endpoint as an `Authorization: Bearer` token |
| `model`          | STRING | Exact model name to send in the request (required by some hosted/gated endpoints; leave empty to let the server use its loaded model) |

## Outputs

|       Output      | Type  | Description          |
|-------------------|-------|----------------------|
| `improved_prompt` | STRING | The enhanced prompt  |
