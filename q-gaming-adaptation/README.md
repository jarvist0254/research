# Adapting SmolLM2-360M to Gaming Text

Thomas D. Jarvis, Founder, JE Horizon LLC

[Read the full Adapting SmolLM2-360M to Gaming Text paper, methods and reproduction steps](https://jehorizon.com/research/q-gaming-adaptation/)

We continued pretraining SmolLM2-360M on gaming and general English for 12 hours on one RTX 4090. All 40 gaming probe rows were in the training data, and the Wikipedia probe used the split the trainer streamed. We have no held-out score for transfer to unseen text. We do not release the game-wiki archive because we did not record its source list or licence.

| Measurement | Observed |
|---|---:|
| Gaming perplexity, base to adapted | 12.20 → 11.06 |
| English perplexity, base to adapted | 10.10 → 9.92 |

## Citation

```bibtex
@techreport{jarvis2026gamingadaptation,
  author      = {Jarvis, Thomas D.},
  title       = {Adapting SmolLM2-360M to Gaming Text},
  institution = {JE Horizon LLC},
  year        = {2026},
  url         = {https://jehorizon.com/research/q-gaming-adaptation/}
}
```

## Attribution

> Thomas D. Jarvis, JE Horizon LLC (https://jehorizon.com)

Original research prose is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the BibTeX in the Citation section above.
