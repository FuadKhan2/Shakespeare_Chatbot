# Assignment 2: Shakespeare RAG System

This project is for CSCI433/933 Assignment 2: Domain Adaptation with Small Language Models.

The goal is to build a Shakespeare-aware RAG system using Hamlet, Macbeth, and Romeo and Juliet.

## Project Structure

```text
assignment2-shakespeare-rag/
├── data/
│   ├── raw/              # Original instructor dataset files
│   └── processed/        # Cleaned/prepared files created by scripts
├── src/
│   ├── prepare_dataset.py
│   ├── build_index.py
│   ├── rag_chatbot.py
│   └── evaluate.py
├── prompts/
│   └── rag_prompt.txt
├── results/
│   └── evaluation_results.csv
├── report/
│   └── assignment2_report.tex
├── .gitignore
├── requirements.txt
└── README.md
```

## Your Role: Data Preprocessing

Run this from the project root:

```bash
python src/prepare_dataset.py
```

This creates:

```text
data/processed/rag_chunks.jsonl
```

Your teammate can use `rag_chunks.jsonl` for the RAG system.

## Important Fields in rag_chunks.jsonl

- `embedding_text`: use this for vector embeddings
- `text`: use this for displaying retrieved evidence
- `play`, `act`, `scene`, `location`, `scene_summary`: use these for evidence metadata

## Recommended Git Workflow

```bash
git checkout -b data-preprocessing
git status
git add src/prepare_dataset.py data/processed/rag_chunks.jsonl README.md
git commit -m "Prepare scene-level RAG dataset"
git push origin data-preprocessing
```

Then create a Pull Request on GitHub.
