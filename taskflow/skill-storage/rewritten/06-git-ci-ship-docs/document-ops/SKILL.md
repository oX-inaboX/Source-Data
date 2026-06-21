---
name: document-ops
description: Create, edit, and extract content from documents: PDFs, spreadsheets, presentations, and natural-language PDF editing. Use for any document workflow.
---

# Document Operations

## §1 PDF Editing (nano-pdf)

Edit PDFs using natural-language instructions.

```bash
uv pip install nano-pdf
nano-pdf edit file.pdf 1 "Change the title to 'Q3 Results'"
nano-pdf edit file.pdf 3 "Update the date from January to February 2026"
```

- Page numbers may be 0-based or 1-based — retry with ±1 if wrong
- Uses LLM under the hood — requires API key
- Works for text changes; complex layout modifications need different approach

## §3 Presentations (powerpoint)

For PPTX files, use `python-pptx` (parses actual structure, better than OCR).

```bash
pip install python-pptx
```

```python
from pptx import Presentation
prs = Presentation("slides.pptx")
for slide in prs.slides:
    for shape in slide.shapes:
        if shape.has_text_frame:
            print(shape.text_frame.text)
```

## §4 Google Workspace

For Gmail, Calendar, Drive, Docs, Sheets — see the `google-workspace` skill (separate).

## §5 Arxiv Papers

```bash
# Abstract
web_extract(urls=["https://arxiv.org/abs/2402.03300"])
# Full paper
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])
```



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
