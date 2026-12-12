# RAG folder

This folder holds the text extracted from the PDFs in `samples/pdf-inputs`, one `.md` file per PDF. It is the retrieval source for the release-notes-updater agent.

Each file uses the same layout as `samples/inputbase` (the `## Section` and `### Title - module` format, or the `Heading:` block format). `src/ingest-inputbase.py` reads these files in the same way it reads `samples/inputbase`, so an item already in a sample is skipped.

The agent writes these files. Edit them by hand only to correct a sentence, and the next ingest will report any text that differs from the sample.
