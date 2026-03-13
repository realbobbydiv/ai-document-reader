# Local Document Reader

Simple local tool for searching information inside your own documents.

You place files in a folder and ask questions about them.  
The tool scans the documents and returns the most relevant sentence and the file it came from.

## Supported files

- TXT
- PDF
- DOCX

## How it works

1. Documents are read from the `data/docs` folder.
2. Text is split into smaller chunks.
3. A search query is matched against the text.
4. The most relevant sentence is returned.

Everything runs locally.

## Setup


