---
name: document-ops
description: "Create, edit, and extract content from documents: PDFs, spreadsheets, presentations, and natural-language PDF editing. Use for any document workflow."
version: 2.0.0
author: Hermes Agent (consolidated from nano-pdf, ocr-and-documents, powerpoint)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [documents, pdf, ocr, editing, productivity]
---

# Document Operations

Create, edit, and extract content from PDFs, spreadsheets, and presentations.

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

## §2 PDF Extraction (ocr-and-documents)

### Remote URL First
Always try `web_extract` first for URLs:
```
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])
```

### Local Extraction

| Feature | pymupdf (~25MB) | marker-pdf (~3-5GB) |
|---------|-----------------|---------------------|
| Text-based PDF | ✅ | ✅ |
| Scanned PDF (OCR) | ❌ | ✅ |
| Tables | Basic | High accuracy |
| Equations/LaTeX | ❌ | ✅ |
| Install size | ~25MB | ~3-5GB |

**Decision:** Use pymupdf unless you need OCR, equations, or complex layout.

### pymupdf
```bash
pip install pymupdf pymupdf4llm
python3 -c "
import pymupdf
doc = pymupdf.open('document.pdf')
for page in doc:
    print(page.get_text())
"
```

### marker-pdf (OCR)
```bash
pip install marker-pdf
marker_single document.pdf --output_dir ./output
```

### Split, Merge, Search
```python
import pymupdf
# Split pages 1-5
doc = pymupdf.open("report.pdf")
new = pymupdf.open()
for i in range(5):
    new.insert_pdf(doc, from_page=i, to_page=i)
new.save("pages_1-5.pdf")

# Search
for i, page in enumerate(doc):
    if page.search_for("revenue"):
        print(f"Page {i+1}: {page.get_text()}")
```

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
