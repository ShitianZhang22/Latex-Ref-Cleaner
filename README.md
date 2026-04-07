# Latex Ref Cleaner

This is a simple tool to clean up LaTeX references in a document. It removes unused references in .bib files.

## Usage

Put two files in `input/`:
- `main.tex`: Your main LaTeX document.
- `references.bib`: Your bibliography file.

Run the script:

```bash
python clean_refs.py
```

The cleaned bibliography will be saved as `output/cleaned_references.bib`.
