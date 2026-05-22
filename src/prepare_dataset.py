"""
Prepare the Shakespeare dataset for the RAG system.

This script:
1. Loads the three scene-level JSONL files from data/raw/
2. Cleans unwanted license/copyright text
3. Combines all scenes into one retrieval-ready file
4. Saves the output as data/processed/rag_chunks.jsonl

Run from the project root:

    python src/prepare_dataset.py
"""

import json
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

SCENE_FILES = [
    "hamlet_scene_chunks.jsonl",
    "macbeth_scene_chunks.jsonl",
    "romeo_and_juliet_scene_chunks.jsonl",
]

BAD_PHRASES = [
    "SHAKESPEARE IS COPYRIGHT",
    "WITH PERMISSION",
    "ELECTRONIC AND MACHINE READABLE",
    "PROHIBITED COMMERCIAL DISTRIBUTION",
    "PROJECT GUTENBERG",
]


def load_jsonl(path):
    """Load a JSONL file into a list of dictionaries."""
    records = []

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip():
                records.append(json.loads(line))

    return records


def clean_text(text):
    """Remove unwanted lines from the text."""
    clean_lines = []

    for line in text.splitlines():
        upper_line = line.upper()

        if any(bad_phrase in upper_line for bad_phrase in BAD_PHRASES):
            continue

        line = line.strip()

        if line:
            clean_lines.append(line)

    return "\n".join(clean_lines)


def prepare_scene_record(record):
    """Convert one scene record into a retrieval-ready chunk."""
    play = record.get("play", "")
    act = record.get("act", "")
    scene = record.get("scene", "")
    location = record.get("location", "")
    scene_id = record.get("scene_id", "")
    scene_summary = record.get("scene_summary", "")
    keywords = record.get("keywords", [])
    original_text = record.get("text", "")

    cleaned_text = clean_text(original_text)

    embedding_text = (
        f"Play: {play}\n"
        f"Act: {act}\n"
        f"Scene: {scene}\n"
        f"Location: {location}\n"
        f"Scene summary: {scene_summary}\n"
        f"Keywords: {', '.join(keywords)}\n"
        f"Original text:\n{cleaned_text}"
    )

    return {
        "chunk_id": scene_id,
        "play": play,
        "act": act,
        "scene": scene,
        "location": location,
        "speaker": "MULTIPLE",
        "scene_summary": scene_summary,
        "keywords": keywords,
        "text": cleaned_text,
        "embedding_text": embedding_text,
        "source_type": "scene_chunk",
    }


def main():
    all_chunks = []

    for filename in SCENE_FILES:
        file_path = RAW_DIR / filename

        if not file_path.exists():
            raise FileNotFoundError(f"Missing file: {file_path}")

        scene_records = load_jsonl(file_path)

        for record in scene_records:
            prepared_record = prepare_scene_record(record)

            if prepared_record["text"]:
                all_chunks.append(prepared_record)

    output_path = PROCESSED_DIR / "rag_chunks.jsonl"

    with open(output_path, "w", encoding="utf-8") as file:
        for chunk in all_chunks:
            file.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"Saved {len(all_chunks)} chunks to {output_path}")


if __name__ == "__main__":
    main()
