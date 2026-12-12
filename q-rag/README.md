# Q-RAG: Binary Passage Relevance on CPU

Thomas D. Jarvis, Founder, JE Horizon LLC

[Read the full Q-RAG: Binary Passage Relevance on CPU paper, methods and reproduction steps](https://jehorizon.com/research/q-rag/)

On 250 NFCorpus and SciFact query–passage pairs, Q-RAG's fixed decision rule scored 89.6%. BGE-small scored 93.2%, a lead of 9 pairs out of 250 (3.6 percentage points), with its threshold tuned on the evaluation labels. Eight systems scored higher than Q-RAG and six of those also ran faster.

| Measurement | Observed |
|---|---:|
| Q-RAG accuracy and latency | 89.6% · 167.86 ms/pair |
| BGE-small accuracy and latency | 93.2% · 37.57 ms/pair |

[Hugging Face model card](https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign)

## Citation

```bibtex
@techreport{jarvis2026qrag,
  author      = {Jarvis, Thomas D.},
  title       = {{Q-RAG}: Binary Passage Relevance on {CPU}},
  institution = {JE Horizon LLC},
  year        = {2026},
  url         = {https://jehorizon.com/research/q-rag/}
}
```

## Attribution

> Thomas D. Jarvis, JE Horizon LLC (https://jehorizon.com)

Original research prose is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the BibTeX in the Citation section above.
