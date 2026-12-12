# LookAtMyQuant on CPU: Qwen3 Memory and Latency

Thomas D. Jarvis, Founder, JE Horizon LLC

[Read the full LookAtMyQuant on CPU: Qwen3 Memory and Latency paper, methods and reproduction steps](https://jehorizon.com/research/lookatmyquant-cpu/)

A CPU comparison of a LookAtMyQuant Qwen3-4B archive (1.118 GiB) and a Qwen3-1.7B Q4_K_S GGUF on llama.cpp found the cached archive 4.72× slower (72.679 s vs 15.384 s median) and higher in peak RSS (9.223 vs 2.009 GiB). A separate packed single-token probe peaked at 2.448 GiB and took 87.010 s to the first token.

| Path | Peak RSS / median latency |
|---|---:|
| 4B trellis, cached | 9.223 GiB / 72.679 s |
| 1.7B Q4_K_S | 2.009 GiB / 15.384 s |

[Hugging Face artifact or research listing](https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-quanted)

## Citation

```bibtex
@techreport{jarvis2026lamqcpu,
  author = {Jarvis, Thomas D.},
  title = {LookAtMyQuant on CPU: Qwen3 Memory and Latency},
  institution = {JE Horizon LLC},
  year = {2026},
  url = {https://jehorizon.com/research/lookatmyquant-cpu/}
}
```

## Attribution

> Thomas D. Jarvis, JE Horizon LLC (https://jehorizon.com)

Original research prose is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the BibTeX in the Citation section above.
