---
name: research-tools
description: Academic research: search arXiv, read papers, track blogs/RSS, and write research papers. Use for any research workflow from literature review to paper submission.
---

# Research Tools

## §1 arXiv Search

```bash
# Search
curl -s "https://export.arxiv.org/api/query?search_query=all:GRPO+reinforcement+learning&max_results=5"

# Parse cleanly
curl -s "https://export.arxiv.org/api/query?search_query=all:transformer&max_results=5" | python3 -c "
import sys, xml.etree.ElementTree as ET
ns = {'a': 'http://www.w3.org/2005/Atom'}
root = ET.parse(sys.stdin).getroot()
for entry in root.findall('a:entry', ns):
    title = entry.find('a:title', ns).text.strip().replace('\n', ' ')
    arxiv_id = entry.find('a:id', ns).text.strip().split('/abs/')[-1]
    print(f'[{arxiv_id}] {title}')
"

# Read paper
web_extract(urls=["https://arxiv.org/abs/2402.03300"])   # abstract
web_extract(urls=["https://arxiv.org/pdf/2402.03300"])   # full paper
```

## §2 Semantic Scholar (Citations, Recommendations)

```bash
# Paper details + citations
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2402.03300?fields=title,authors,citationCount,year"

# Who cited this paper
curl -s "https://api.semanticscholar.org/graph/v1/paper/arXiv:2402.03300/citations?fields=title,year&limit=10"

# Recommendations
curl -s -X POST "https://api.semanticscholar.org/recommendations/v1/papers/" \
  -H "Content-Type: application/json" \
  -d '{"positivePaperIds": ["arXiv:2402.03300"], "negativePaperIds": []}'
```

## §3 Blog/RSS Monitoring (blogwatcher)

```bash
# Install
go install github.com/JulienTant/blogwatcher-cli/cmd/blogwatcher-cli@latest

# Add blog
blogwatcher-cli add "Blog Name" https://example.com

# Scan for updates
blogwatcher-cli scan

# List unread
blogwatcher-cli articles

# Mark read
blogwatcher-cli read 1

# Import from OPML
blogwatcher-cli import subscriptions.opml
```

## §4 Research Paper Writing

End-to-end pipeline for producing publication-ready ML/AI papers (NeurIPS, ICML, ICLR, ACL, AAAI, COLM).



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.
