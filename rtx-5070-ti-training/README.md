# Training a 308M Decoder on an RTX 5070 Ti

Thomas D. Jarvis, Founder, JE Horizon LLC

[Read the full Training a 308M Decoder on an RTX 5070 Ti paper, methods and reproduction steps](https://jehorizon.com/research/rtx-5070-ti-training/)

Our May 2026 training audit reports 2,392.5 tokens/s for a 60-step benchmark at a 512-token batch target and 13,617.1 tokens/s for a 1,861-step run at a 3,072-token target on the same RTX 5070 Ti. The 5.69× ratio compares those two run types. The launch files record configuration, and the per-run logs are no longer available. The audit also records a slowdown at 4,096 tokens and an out-of-memory result at 6,144.

| Measurement | Project audit |
|---|---:|
| 512-token target, 60-step benchmark | 2,392.5 training tokens/s |
| 3,072-token target, 1,861-step run | 13,617.1 training tokens/s |
| 6,144-token short probe | Out of memory |

## Citation

```bibtex
@techreport{jarvis2026rtx5070titraining,
  author = {Jarvis, Thomas D.},
  title = {Training a 308M Decoder on an RTX 5070 Ti},
  institution = {JE Horizon LLC},
  year = {2026},
  url = {https://jehorizon.com/research/rtx-5070-ti-training/}
}
```

## Attribution

> Thomas D. Jarvis, JE Horizon LLC (https://jehorizon.com)

Original research prose is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the BibTeX in the Citation section above.
