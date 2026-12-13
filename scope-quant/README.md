# SCOPE-Quant: Fitting Low-Bit Qwen4 PLE Weights

Thomas D. Jarvis, Founder, JE Horizon LLC

**The hybrid used 25% less storage (17.4 GB vs 23.1 GB). Top-1 agreement dropped 1.88 percentage points and perplexity rose about 9%.** The SCOPE hybrid replaces AtomicChat's 11.52 GB Q4_0 per-layer token embedding shard with a 5.76 GB SCOPE-fitted Q2_0 table. Shard 1 is byte-identical to AtomicChat's IQ2_XXS main shard.

| Build | Size (GB) | Top-1 agreement | Mean KL | Perplexity |
|---|---:|---:|---:|---:|
| JEH-SCOPE hybrid | 17.38 | 88.12% | 0.3474 | 2.004 |
| AtomicChat IQ2_XXS | 23.14 | 90.00% | 0.2577 | 1.836 |
| AtomicChat Q8_0 reference | 59.99 | — | — | 1.588 |

The quality comparison used one run on one text sample with 48 chunks, 12,240 scored positions and a 512-token context. Agreement and KL use AtomicChat Q8_0 logits as the reference. These results do not measure general task accuracy. On the RTX 5070 Ti with `--n-cpu-moe 12`, the hybrid measured 60.9 median decode tok/s and 9,757 MiB total-card peak VRAM. The speed figure measures generation. Peak memory includes total card usage.

## Verify the release

Download both GGUF shards and `qwen4-pretok.patch` from the [pinned model revision](https://huggingface.co/tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB/tree/2ee40bf68f77390642c674b99d1311993ec0547d). Save [SHA256SUMS](SHA256SUMS) alongside those three files. In that directory run the following with GNU coreutils.

```sh
sha256sum --check SHA256SUMS
```

Expect three OK lines. The two GGUF checksums come from the Hub's LFS metadata. The patch checksum was computed from its downloaded bytes. The shards contain 11,619,170,592 and 5,760,129,216 bytes respectively. Keep both files together and point the server at shard 1.

**Skip patching the pinned build.** The [llama.cpp source at 72a780e](https://github.com/ggml-org/llama.cpp/blob/72a780e6a6b5e64aee96379f67765760003d7948/src/llama-vocab.cpp) already maps `qwen4` to the Qwen35 pre-tokenizer with `ignore_merges` enabled. The separate patch is for trees missing this mapping. Binary compatibility depends on the build.

See the [model card](https://huggingface.co/tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB/blob/2ee40bf68f77390642c674b99d1311993ec0547d/README.md) for runtime settings and the [research report](https://jehorizon.com/research/jeh-scope/) for methods. The example server command uses `--n-cpu-moe 30`. The 60.9 tok/s row above used 12.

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
