# Lesson 04 — Docker for ML

## Why it matters

Machine learning code often works on one laptop but fails somewhere else because Python versions, system libraries, or files are different. Packaging a model service as a container makes the runtime predictable. This matters when you need to share, test, or deploy the service you built in the previous lesson.

## Prerequisites

- [Lesson 03: Model Serving with FastAPI](03_model_serving_fastapi.md)
- [Module 7: Working with LLMs Locally](../../07_working_with_llms_locally/README.md)

## Key terms

- **Container**: A running, isolated process environment created from an image. It includes the app and its dependencies but shares the host machine's operating system kernel.
- **Image**: A packaged, read-only template used to create containers. An image contains files, libraries, and startup instructions.
- **Layer**: One read-only filesystem slice inside an image. Layers stack on top of each other to form the final image.
- **Dockerfile**: A text file with step-by-step instructions for building an image.
- **Tag**: A human-readable label attached to an image version, such as `ml-service:0.1`.
- **Volume**: Storage mounted into a container so data can persist or be shared without baking it into the image.
- **Port mapping**: A rule that connects a port on the host machine to a port inside a container, so outside requests can reach the app.
- **Build context**: The set of files sent to the image builder when building from a Dockerfile.
- **Base image**: The starting image named in a Dockerfile (for example, a Python image) that provides the initial filesystem and runtime.

## Intuition

Think of an image as a recipe snapshot and a container as a meal cooked from it. The Dockerfile is the recipe. Each instruction adds a layer, like adding ingredients in order. A volume is a pantry shelf outside the meal box: useful for large model files you do not want to rebuild into every image. A port mapping is the door number that lets people outside the box reach the service inside.

For an ML service, this means the same **API** (an application programming interface, a defined way for programs to send requests and receive responses) and **endpoint** (a specific URL path on that API that handles a request) from [Lesson 03](03_model_serving_fastapi.md) can run the same way on another machine.

```text
Dockerfile  --build-->  Image (layers)  --run-->  Container
                                        \-- port mapping: host 8000 -> container 8000
                                        \-- volume: model-cache mounted at /cache
```

## Formal explanation

An image is built as an ordered sequence of layers. If a Dockerfile has steps that produce layers of sizes $s_1, s_2, ..., s_n$, the final image size (before compression details) is approximately:

$$
S_{image} = \sum_{i=1}^{n} s_i
$$

At runtime, a container adds a writable layer on top of the image layers. The image itself stays unchanged.

Two runtime mappings are common for ML services:
- **Port mapping**: `host_port:container_port` forwards traffic from the host to the container process.
- **Volume mount**: `volume_name:container_path` makes external storage available inside the container.

Versioned tags make images traceable. For example, `ml-service:0.1` identifies a specific build; rebuilding with changes should produce a new tag such as `ml-service:0.2`.

## Worked example

Suppose we build an ML API image with three layers:
- base image: 500 MB
- dependency layer: 300 MB
- app layer: 20 MB

Total image size:

$$
S_{image} = 500 + 300 + 20 = 820\ \text{MB}
$$

Now run the container with:
- port mapping `8000:8000` (host port 8000 forwards to container port 8000)
- a model cache volume of 2 GB mounted for downloaded model files

Interpretation:
- The image is 820 MB.
- The 2 GB model cache is stored in a volume, not counted as part of the 820 MB image layers.
- A request to `http://localhost:8000` on the host reaches port 8000 inside the container.

## Code example

Run: `python modules/14_mlops_and_deployment/notebooks/04_docker_layers.py`

```python
# Simulate image layers and runtime settings for an ML container.
# This uses only the Python standard library.

layers = [
    {"name": "base image", "size_mb": 500},
    {"name": "dependency layer", "size_mb": 300},
    {"name": "app layer", "size_mb": 20},
]

# Compute total image size by summing layer sizes.
total_mb = sum(layer["size_mb"] for layer in layers)
assert total_mb == 820, f"Expected 820 MB, got {total_mb} MB"

# Runtime settings (reference values, not Docker commands).
host_port = 8000
container_port = 8000
model_cache_volume_gb = 2

print("Image layers:")
for layer in layers:
    print(f"- {layer['name']}: {layer['size_mb']} MB")

print(f"Total image size: {total_mb} MB")
print(f"Port mapping: host {host_port} -> container {container_port}")
print(f"Model cache volume: {model_cache_volume_gb} GB (mounted, not baked into image)")

# A small sanity check: volume is separate from image layers.
assert model_cache_volume_gb == 2
print("All checks passed.")
```

A minimal Dockerfile for a FastAPI-like app (reference only, not executed):

```dockerfile
# Start from a small Python base image.
FROM python:3.12-slim

# Set a working directory inside the image.
WORKDIR /app

# Install dependencies in a separate layer for better rebuild caching.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code.
COPY . .

# Document the port the app listens on.
EXPOSE 8000

# Run the API server.
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

Reference commands (not executed here):

```bash
# docker build -t ml-service:0.1 .
# docker run -p 8000:8000 -v model-cache:/cache ml-service:0.1
```

## Common mistakes and pitfalls

- **Huge layers from copying caches**: Copying `.venv/`, model downloads, or dataset caches into the build context makes images large and slow to build. Use a `.dockerignore` and mount large files as volumes.
- **Running as root**: Defaulting to root increases risk if the container is compromised. Create and use a non-root user for the app.
- **No health check**: Without a health check, an orchestrator or operator cannot tell if the service is alive but broken. Add a simple health endpoint and container health check.
- **Unversioned tags**: Using only `latest` makes it hard to know which code is running or to roll back. Use explicit version tags like `ml-service:0.1`.

## Practice

1. 🟢 List the three layers in the worked example and compute the total image size.
2. 🟡 Explain why a 2 GB model cache mounted as a volume does not increase the image size.
3. 🔴 You changed only `app.py`. Which Dockerfile instruction order helps avoid reinstalling dependencies on every rebuild, and why?

## Recap

- A Dockerfile builds an image made of layers; a container is a running instance of that image.
- Port mappings expose container services to the host; volumes keep large or changing data outside image layers.
- Versioned tags and small, clean build contexts make ML services easier to reproduce and debug.

### Self-check questions

1. What is the difference between an image and a container?
2. If an image has layers of 500 MB, 300 MB, and 20 MB, what is the total size?
3. Why is a volume useful for ML model files?

## Further reading

- Docker Docs, "Dockerfile reference": https://docs.docker.com/reference/dockerfile/
- Docker Docs, "Volumes": https://docs.docker.com/engine/storage/volumes/
- Docker Docs, "Build context": https://docs.docker.com/build/concepts/context/
