"""
Lesson 01 demo: Ollama API contract (offline simulation).

This script simulates the Ollama generate endpoint without requiring Ollama
to be installed or any model to be downloaded.

Run:
    python modules/07_working_with_llms_locally/notebooks/01_ollama_api_mock.py
"""

from __future__ import annotations

import json
from typing import Any


def validate_generate_request(payload: dict[str, Any]) -> None:
    """Validate the minimal fields for a /api/generate-style request."""
    required = ["model", "prompt"]
    missing = [key for key in required if key not in payload]
    if missing:
        raise ValueError(f"Missing required fields: {missing}")

    if not isinstance(payload["model"], str) or not payload["model"].strip():
        raise ValueError("model must be a non-empty string")
    if not isinstance(payload["prompt"], str) or not payload["prompt"].strip():
        raise ValueError("prompt must be a non-empty string")

    options = payload.get("options", {})
    if not isinstance(options, dict):
        raise ValueError("options must be an object/dict when provided")

    # Simple numeric checks to teach parameter validation.
    if "temperature" in options and not (0.0 <= float(options["temperature"]) <= 2.0):
        raise ValueError("temperature should be between 0.0 and 2.0")
    if "num_predict" in options and int(options["num_predict"]) <= 0:
        raise ValueError("num_predict must be positive")


def mock_model_generate(prompt: str, max_tokens: int = 40) -> str:
    """Tiny deterministic mock model used only for offline teaching."""
    # This is NOT a real LLM. It returns a predictable response so learners can
    # focus on the request/response contract.
    prompt_lower = prompt.lower()
    if "quantization" in prompt_lower:
        text = (
            "Quantization stores model weights with fewer bits to reduce memory use "
            "and often speed up local inference."
        )
    elif "prompt engineering" in prompt_lower:
        text = (
            "Prompt engineering means writing clear instructions, constraints, and "
            "output formats so model responses are reliable."
        )
    else:
        text = "This is a simulated local model response for: " + prompt.strip()

    # Simulate token limiting by truncating whitespace-delimited chunks.
    words = text.split()
    return " ".join(words[:max_tokens])


def ollama_generate_mock(payload: dict[str, Any]) -> dict[str, Any] | list[dict[str, Any]]:
    """Simulate Ollama /api/generate in streaming and non-streaming modes."""
    validate_generate_request(payload)

    options = payload.get("options", {})
    max_tokens = int(options.get("num_predict", 40))
    stream = bool(payload.get("stream", False))
    full_response = mock_model_generate(payload["prompt"], max_tokens=max_tokens)

    if not stream:
        return {
            "model": payload["model"],
            "created_at": "2026-12-21T00:00:00Z",
            "response": full_response,
            "done": True,
            "done_reason": "stop",
            "prompt_eval_count": len(payload["prompt"].split()),
            "eval_count": len(full_response.split()),
        }

    # Streaming simulation: emit small chunks in order, then done=true.
    words = full_response.split()
    chunk_size = 4
    chunks: list[dict[str, Any]] = []
    for i in range(0, len(words), chunk_size):
        part = " ".join(words[i : i + chunk_size])
        # Add a trailing space except for the final chunk.
        if i + chunk_size < len(words):
            part += " "
        chunks.append(
            {
                "model": payload["model"],
                "created_at": "2026-12-21T00:00:00Z",
                "response": part,
                "done": False,
            }
        )
    chunks.append(
        {
            "model": payload["model"],
            "created_at": "2026-12-21T00:00:00Z",
            "response": "",
            "done": True,
            "done_reason": "stop",
        }
    )
    return chunks


def assemble_stream(chunks: list[dict[str, Any]]) -> str:
    """Assemble streamed chunks in order until done=true."""
    parts: list[str] = []
    for chunk in chunks:
        parts.append(chunk.get("response", ""))
        if chunk.get("done") is True:
            break
    return "".join(parts)


def main() -> None:
    # Real Ollama commands (examples; require Ollama installed + model pulled):
    #   ollama pull llama3.2:3b
    #   ollama run llama3.2:3b "Explain quantization in one sentence"
    #   curl http://localhost:11434/api/generate -d '{"model":"llama3.2:3b","prompt":"Hi","stream":false}'

    request = {
        "model": "llama3.2:3b",
        "prompt": "Explain quantization in one sentence.",
        "stream": False,
        "options": {"temperature": 0.2, "num_predict": 30},
    }

    print("=== Request (non-streaming) ===")
    print(json.dumps(request, indent=2))

    response = ollama_generate_mock(request)
    assert isinstance(response, dict)
    print("\n=== Response (non-streaming) ===")
    print(json.dumps(response, indent=2))

    print("\n=== Request (streaming) ===")
    stream_request = dict(request)
    stream_request["stream"] = True
    print(json.dumps(stream_request, indent=2))

    chunks = ollama_generate_mock(stream_request)
    assert isinstance(chunks, list)
    print("\n=== Stream chunks ===")
    for i, chunk in enumerate(chunks, start=1):
        print(f"chunk {i}: {json.dumps(chunk)}")

    assembled = assemble_stream(chunks)
    print("\n=== Assembled streamed text ===")
    print(assembled)

    # Small sanity check: streaming and non-streaming should match for this mock.
    assert assembled == response["response"]
    print("\nCheck passed: streamed output matches non-streamed output.")


if __name__ == "__main__":
    main()
