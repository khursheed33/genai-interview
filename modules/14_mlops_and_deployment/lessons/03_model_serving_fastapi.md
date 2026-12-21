# Lesson 03 — Model Serving with FastAPI

## Why it matters

A trained model is useful only when other software can call it reliably. **Model serving** turns a model into a predictable interface: inputs go in, outputs come out, and errors are reported clearly. This lesson shows the core ideas using plain Python so the serving logic is easy to understand before using a web framework.

## Prerequisites

- [Module 3: Classical ML](../../03_classical_ml/README.md)
- [Module 4: Deep Learning Fundamentals](../../04_deep_learning_fundamentals/README.md)
- [Module 7: Working with LLMs Locally](../../07_working_with_llms_locally/README.md)
- [Module 11: Evaluation and Observability](../../11_evaluation_and_observability/README.md)

## Key terms

- **API**: A defined way for one program to interact with another program.
- **Endpoint**: A specific API operation or URL path that accepts inputs and returns outputs.
- **Request**: The input sent to an endpoint.
- **Response**: The output returned by an endpoint.
- **JSON**: A lightweight text format for representing structured data as key-value pairs and lists.
- **Schema**: A description of the expected structure and types of data (for example, which fields a request must contain).
- **Serialization**: Converting data into a format that can be transmitted or stored, such as JSON text.
- **Deserialization**: Converting transmitted data (such as JSON text) back into a program object.
- **Token**: A small unit of text (such as a word piece) that a language model reads or produces (as covered in Module 6).
- **Status code**: A numeric code that indicates the result of a request (for example, success or an input error).
- **Latency**: The time it takes to handle one request, usually measured in milliseconds.
- **p95 latency**: A latency value such that 95% of measured requests are at or below it.
- **Streaming**: Sending a response in parts over time instead of waiting to send one complete response at the end.
- **FastAPI**: A Python web framework for building APIs.

## Intuition

An API is like a service counter. The request is the form you submit. The schema is the rule for how the form must be filled out. The endpoint is the specific counter window that handles that form. The response is what you get back, and the status code is the short result label (accepted, rejected, etc.).

For model serving, the key goal is consistency: the same kind of request should produce a predictable response shape, and invalid requests should fail clearly.

```text
client request (JSON) -> endpoint -> validate schema -> run model logic -> response (JSON)
```

## Formal explanation

A minimal serving flow has four steps:

1. **Receive a request** (often JSON after deserialization into a Python object).
2. **Validate against a schema** (required fields, types, allowed ranges).
3. **Execute model logic** and measure latency.
4. **Return a response** with a status code and serialized output.

Latency is measured per request. For a list of latencies, a common summary is the **p95 latency**. One simple method is the nearest-rank method:

- Sort latencies in ascending order: $x_1 \le x_2 \le ... \le x_n$
- Compute rank $r = \lceil 0.95 \times n \rceil$
- The p95 value is $x_r$

**Streaming** is useful when output is produced gradually (for example, token by token). Instead of waiting for the full result, the server sends chunks as they become available. This can improve perceived responsiveness, but the response format and error handling must be designed carefully.

## Worked example

### Request/response example

A client sends this request to a text-generation endpoint:

```json
{"text": "hello", "max_tokens": 5}
```

The service validates the schema (`text` is present, `max_tokens` is present) and returns:

```json
{"text": "hi", "tokens": 2, "latency_ms": 42}
```

Interpretation:
- Request asked to generate up to 5 tokens from input `"hello"`.
- Response returned `"hi"` (2 tokens) in 42 ms.
- The response has a clear schema: `text`, `tokens`, `latency_ms`.

### p95 latency calculation

Measured latencies (ms) for 5 requests:

`[10, 20, 30, 40, 100]`

Use nearest-rank:

- $n = 5$
- $r = \lceil 0.95 \times 5 \rceil = \lceil 4.75 \rceil = 5$
- The 5th value in the sorted list is 100 ms

So the p95 latency is **100 ms**. This means 95% of requests (by this rank method) are at or below 100 ms, and in this small sample the slowest request determines p95.

## Code example

Run: `python modules/14_mlops_and_deployment/notebooks/03_serving_sim.py`

```python
# A tiny offline "serving" example using only the standard library.
# This simulates request validation, response creation, and p95 latency calculation.
import math


def p95(values):
    """Compute p95 using the nearest-rank method."""
    if not values:
        raise ValueError("values must not be empty")
    ordered = sorted(values)
    rank = math.ceil(0.95 * len(ordered))  # 1-based rank
    index = rank - 1  # convert to 0-based Python index
    return ordered[index]


def route(request):
    """Toy endpoint handler: validates input and returns a response dict."""
    # Schema check: required keys must exist.
    required_keys = {"text", "max_tokens"}
    missing = required_keys - set(request.keys())
    if missing:
        return {
            "status_code": 400,
            "body": {"error": f"Missing required keys: {sorted(missing)}"},
        }

    # Basic type/value checks (a real API would do more).
    if not isinstance(request["text"], str):
        return {"status_code": 400, "body": {"error": "text must be a string"}}
    if not isinstance(request["max_tokens"], int) or request["max_tokens"] < 1:
        return {"status_code": 400, "body": {"error": "max_tokens must be an int >= 1"}}

    # Toy "model" logic: return a short greeting and count tokens as words.
    output_text = "hi"
    tokens_used = len(output_text.split())
    latency_ms = 42  # pretend measured latency for this single request

    return {
        "status_code": 200,
        "body": {
            "text": output_text,
            "tokens": tokens_used,
            "latency_ms": latency_ms,
        },
    }


# Example request/response
request = {"text": "hello", "max_tokens": 5}
response = route(request)
print("status_code:", response["status_code"])
print("response_body:", response["body"])

# p95 latency example
latencies_ms = [10, 20, 30, 40, 100]
print("latencies_ms:", latencies_ms)
print("p95_latency_ms:", p95(latencies_ms))
```

### FastAPI example (reference only, not executed in this offline repo)

```python
# REFERENCE ONLY: requires FastAPI and a server (not run in this offline lesson).
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class GenerateRequest(BaseModel):
    text: str
    max_tokens: int


class GenerateResponse(BaseModel):
    text: str
    tokens: int
    latency_ms: int


@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest) -> GenerateResponse:
    # Real code would call a model here.
    return GenerateResponse(text="hi", tokens=2, latency_ms=42)
```

## Common mistakes and pitfalls

- **No schema validation**: Missing or wrong-typed fields can cause confusing failures deep in the code.
- **Returning inconsistent response shapes**: Clients break when field names or types change unexpectedly.
- **Ignoring latency tails**: Average latency can look fine while p95 latency is poor.
- **Confusing streaming with faster total time**: Streaming can improve perceived responsiveness, but the total work may be the same.
- **Hiding errors**: Returning a success-shaped response for invalid input makes debugging harder; use clear status codes and messages.

## Practice

1. 🟢 For the request `{"text": "hello", "max_tokens": 5}`, name the schema fields and the response fields in the worked example.
2. 🟡 Compute p95 (nearest-rank) for latencies `[5, 5, 10, 10, 10, 20]`. Show the rank calculation.
3. 🔴 A client sends `{"max_tokens": 5}` (missing `text`). What should the endpoint return, and why is a clear status code helpful?

## Recap

- Model serving exposes model logic through an API with clear requests and responses.
- Schemas and status codes make the interface predictable and easier to debug.
- Latency metrics like p95 summarize tail behavior better than a single average.

### Self-check questions

1. What is the difference between an API and an endpoint?
2. Why is serialization needed when sending responses between programs?
3. When is streaming useful, and what does it not guarantee?

## Further reading

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MDN Web Docs: HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [Google SRE Book: Monitoring Distributed Systems (latency and percentiles)](https://sre.google/sre-book/monitoring-distributed-systems/)
