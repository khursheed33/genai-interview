# Multimodal Study Companion

## Goal

Build a local study helper that accepts an image or short audio clip and produces a text explanation, description, or transcript. Keep image understanding and speech recognition as distinct tasks with their own limits.

## What to implement

- Image upload and validation with size, format, and resolution limits.
- A local vision-language model or a clearly labeled mock adapter for image question-answering.
- A local speech-to-text pipeline for short audio, with transcript and optional timestamps if supported.
- A simple interface that lets the user ask a question about an image or review/edit a transcript.
- Source modality, model/runtime, processing duration, and uncertainty limitations in the result view.
- A deletion/clear action for uploaded files and generated results.

## Example tasks

- Image: `Describe the chart axes and summarize the visible trend. Do not infer values that are unreadable.`
- Audio: transcribe a short lecture note, then let the user correct names and technical terms.

## Acceptance criteria

- Unsupported formats, oversized files, and empty inputs receive clear validation errors.
- The image model does not claim to read illegible small text as certain.
- The audio workflow clearly labels an automatic transcript as fallible and allows correction.
- Test at least 10 examples across clear, ambiguous, and unsupported cases.
- Document local memory/runtime requirements and any data that must leave the device.

## Suggested implementation order

1. Define separate image and audio interfaces.
2. Test file validation and lifecycle without loading models.
3. Add one local model/runtime per modality.
4. Add review, correction, and deletion flows.
5. Evaluate against hand-written expected descriptions/transcripts and document errors.

## Constraints

- Do not identify people in images or infer sensitive attributes.
- Do not treat generated descriptions or transcripts as authoritative records.
- Never retain uploads beyond the documented user-controlled workflow.
