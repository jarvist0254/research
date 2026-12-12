# SCOPE-Quant: Fitting Low-Bit Qwen4 PLE Weights

Thomas D. Jarvis, Founder, JE Horizon LLC

**25% smaller (17.4 GB vs 23.1 GB) for a small measured quality loss.** The SCOPE hybrid replaces AtomicChat's 11.52 GB Q4_0 per-layer token embedding shard with a 5.76 GB SCOPE-fitted Q2_0 table. Shard 1 is byte-identical to AtomicChat's IQ2_XXS main shard.

| Build | Size (GB) | Top-1 agreement | Mean KL | Perplexity |
|---|---:|---:|---:|---:|
| JEH-SCOPE hybrid | 17.38 | 88.12% | 0.3474 | 2.004 |
| AtomicChat IQ2_XXS | 23.14 | 90.00% | 0.2577 | 1.836 |
| AtomicChat Q8_0 reference | 59.99 | — | — | 1.588 |

Matched measurements use 48 chunks against AtomicChat Q8_0. On the RTX 5070 Ti with `--n-cpu-moe 12`, the hybrid measured 60.9 median decode tok/s and 9,757 MiB total-card peak VRAM. The model card includes the tested llama.cpp patch and more settings.

[Download the GGUF and llama.cpp patch](https://huggingface.co/tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB) · [Read the full research report](https://jehorizon.com/research/jeh-scope/)

## Citation

```bibtex
@techreport{jarvis2026scopequant,
  author = {Jarvis, Thomas D.},
  title = {{SCOPE-Quant}: Fitting Low-Bit Qwen4 PLE Weights},
  institution = {JE Horizon LLC},
  year = {2026},
  url = {https://jehorizon.com/research/jeh-scope/},
  note = {Technical report}
}
```
