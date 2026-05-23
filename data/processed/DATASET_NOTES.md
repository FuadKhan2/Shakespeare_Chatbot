# Processed Dataset Notes

## File

`rag_chunks.jsonl`

## Purpose

This file is the processed retrieval dataset for the Shakespeare RAG system.

## Source Files

The dataset was created from:

- `hamlet_scene_chunks.jsonl`
- `macbeth_scene_chunks.jsonl`
- `romeo_and_juliet_scene_chunks.jsonl`

## Chunking Strategy

The current version uses one scene per chunk.

This was chosen because scene-level chunks are simple, stable, and already supported by the instructor-provided dataset.

## Important Fields

- `chunk_id`: unique ID for each scene chunk
- `play`: play name
- `act`: act number
- `scene`: scene number
- `location`: scene location, if available
- `speaker`: set to `MULTIPLE` because each scene contains multiple speakers
- `scene_summary`: short summary of the scene
- `keywords`: useful retrieval keywords
- `text`: original Shakespeare scene text, used for evidence display
- `embedding_text`: combined metadata + summary + original text, used for embeddings
- `source_type`: currently `scene_chunk`

## How RAG Should Use This File

Use `embedding_text` to create embeddings.

Use `text` to display retrieved evidence.

Use `play`, `act`, `scene`, `location`, and `scene_summary` when showing citations/evidence to users.

## Known Limitations

- Scene chunks can be long.
- Speaker is not specific because chunks contain full scenes.
- Some locations are empty because the source dataset does not always provide location data.
- A future improved version may use utterance-level or overlapping chunks for more precise retrieval.