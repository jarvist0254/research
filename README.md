<!-- jeh-hero -->
<div align="center">

# 🧬 JE Horizon Research

**Empirical Local-AI Studies — Crystallization · JEH-SCOPE Quantization · LAMQ CPU Latency · Elastic Intelligence · Q-RAG · Scratch Bases**

[![Full Papers](https://img.shields.io/badge/Technical_Reports-jehorizon.com%2Fresearch-0ea5e9?style=for-the-badge)](https://jehorizon.com/research/)
[![Hugging Face Models](https://img.shields.io/badge/Hugging_Face-28%2B_Pinned_Artifacts-f59e0b?style=for-the-badge)](https://huggingface.co/tjarvis91)
[![Pool Forge](https://img.shields.io/badge/Pool_Forge_%26_J--Link-Patent_Pending-10b981?style=for-the-badge)](https://github.com/jarvist0254/poolforge)
[![Open Pool Forge in Store](https://img.shields.io/badge/🪟_Pool_Forge-Open_in_Microsoft_Store-0078D4?style=for-the-badge&logo=windows&logoColor=white)](https://apps.microsoft.com/detail/9PD4M5KH2TQC?launch=true&mode=full)
[![License](https://img.shields.io/badge/Prose-CC_BY_4.0_%7C_Code_Apache--2.0-0f172a?style=for-the-badge)](./LICENSE-APACHE-2.0)
[![Discord](https://img.shields.io/badge/Discord-Research_%26_Benchmarks-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/PtuHZDv5ju)

[**Cluster Shell**](./cluster-shell/) · [**Elastic Intelligence**](./elastic-intelligence/) · [**Crystallization**](./legacy-brain-crystallization/) · [**JEH-SCOPE**](./scope-quant/) · [**LAMQ CPU**](./lookatmyquant-cpu/) · [**Q-RAG**](./q-rag/) · [**RTX 5070 Ti Training**](./rtx-5070-ti-training/) · [**SHA-256 Verifier**](./model-files/)

</div>

> **Intellectual Property Note:** **Pool Forge** and **J-Link** multi-GPU workload and memory allocation technologies referenced in the research previews below are **patent pending** and proprietary to **JE Horizon LLC** ([🪟 Open Pool Forge in Microsoft Store](https://apps.microsoft.com/detail/9PD4M5KH2TQC?launch=true&mode=full)).

---
<!-- /jeh-hero -->

# JE Horizon Research

Thomas D. Jarvis, Founder, JE Horizon LLC

**Community:** [Join the JE Horizon Discord][je-horizon-discord] for questions, benchmarks, and early access.

[Read the full technical reports at JE Horizon](https://jehorizon.com/research/)

- [Cluster Shell: Routed Specialists and Runtime Evidence](./cluster-shell/)
- [Elastic Intelligence: A CPU Study of Neural Connections](./elastic-intelligence/)
- [Legacy Brain Crystallization: Weighted Corpus Compression](./legacy-brain-crystallization/)
- [LookAtMyQuant on CPU: Qwen3 Memory and Latency](./lookatmyquant-cpu/)
- [Q-RAG: Binary Passage Relevance on CPU](./q-rag/)
- [Training a 308M Decoder on an RTX 5070 Ti](./rtx-5070-ti-training/)
- [Adapting SmolLM2-360M to Gaming Text](./q-gaming-adaptation/)
- [Model files and offline SHA-256 checker](./model-files/) for 28 pinned Hugging Face repositories
- [JEH-SCOPE: Qwen4 PLE quantization](./scope-quant/) · [17.4 GB GGUF](https://huggingface.co/tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB)

## Qovaryx scratch bases

Qovaryx scratch bases are randomly initialized starting points for training experiments. The v1 repositories remain available for reference. Use v2 for a standard Transformers training starter or experimental v3 to explore selective execution of model components.

| Size | v1 · original | v2 · modernized | v3 · Elastic Intelligence |
| --- | --- | --- | --- |
| 50M | [50M v1](https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base) | [50M v2](https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2) | |
| 350M | [350M v1](https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base) | [350M v2](https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2) | |
| 1B | [1B v1](https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base) | [1B v2](https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2) | [1B v3 experimental](https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental) |
| 3B | [3B v1](https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base) | [3B v2](https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2) | Coming soon · pending review |

### What changed in v2

The original templates used custom or incomplete loading paths and PyTorch pickle weight files. All four v2 sizes use a stock Llama decoder and safetensors, so they load through standard Transformers Auto classes without running remote model code. The redesign uses deeper, narrower decoders, drops task-specific heads, and adds width- and depth-scaled initialization, a shared 32,000-entry tokenizer with chat and tool markers, and a training starter with finite-loss checks. Start a fresh run with v2. The new shapes and tokenizer make v1 checkpoints incompatible.

All four initialized models passed stock loading and finite forward-pass checks. The 20-step runs check that training executes on a small templated sample. The 3B run used a reduced-precision CPU recipe. Model quality and full-context behavior remain unmeasured, the 1B architecture is an unvalidated interpolation, and exact seed reproduction depends on the PyTorch version. On the held-out tokenizer comparison with v1 3B, v2 used fewer tokens for Python and more for English prose and number-heavy JSON.

### What v3 tests

The published 1B Elastic Intelligence template reuses the v2 tokenizer. It combines a foundation and two specialists with gated connections and nine selectable execution modes. The release uses random weights and custom model code. The smoke runs exercise the implementation. Language-model quality, efficiency gains, and learned routing remain unvalidated. The separate [Elastic Intelligence paper](https://jehorizon.com/research/elastic-intelligence/) reports a digit experiment.

Hugging Face collections · [Qovaryx](https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48) · [tjarvis91](https://huggingface.co/collections/tjarvis91/je-horizon-research-6b1caf7492de2f0b690a7035)

[Read the release notes on JE Horizon](https://jehorizon.com/research/qovaryx-scratch-bases/).

## Research previews

### Pool Forge

Research preview - method not yet published

For Windows developers and local AI users who are running out of GPU memory. In a lab test, a 14B model ran across an RTX 5070 Ti (16 GB) and an RTX 5050 (8 GB) after each card was ruled out on its own under the test conditions. On the RTX 5070 Ti, an opt-in prototype reached about 2.3× the standard generation rate on repetitive code. Prose ran slower, and outputs can differ from standard decoding. Next we’ll test more workloads before expanding availability.

[Read the preview](https://jehorizon.com/research/pool-forge/) · [Pool Forge](https://jehorizon.com/poolforge/) · [Microsoft Store 1.0 coming soon](https://apps.microsoft.com/detail/9PD4M5KH2TQC)

### J-Link

Research preview - method not yet published

J-Link is in development for developers and researchers who need to run AI workloads on their own Windows PCs. Next we’ll validate which setups we can support. [Follow the research preview](https://jehorizon.com/research/jlink/).

Preview text by Thomas D. Jarvis, Founder, JE Horizon LLC. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Attribution

> Thomas D. Jarvis, JE Horizon LLC (https://jehorizon.com)

Original research prose is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). First-party code, if added, is covered by [Apache-2.0](./LICENSE-APACHE-2.0) and [NOTICE](./NOTICE).

```bibtex
@misc{jarvis2026research,
  author = {Jarvis, Thomas D.},
  title = {{JE Horizon Research}},
  organization = {JE Horizon LLC},
  year = {2026},
  url = {https://jehorizon.com/research/}
}
```

Questions or feedback? [Join the JE Horizon Discord][je-horizon-discord].

[je-horizon-discord]: https://discord.gg/PtuHZDv5ju

<!-- jeh-ecosystem-nav -->
---

<div align="center">

### 🧭 Explore the JE Horizon Ecosystem & Open in Microsoft Store

| 🖥️ Multi-GPU & OS | 🪟 Microsoft Store Windows Apps *(Click `🪟 Open in Store` to Launch Store App)* | 🔬 Local-AI Research & Models |
|---|---|---|
| [**Pool Forge** *(Patent Pending)*](https://github.com/jarvist0254/poolforge) · [🪟 Open in Store](https://apps.microsoft.com/detail/9PD4M5KH2TQC?launch=true&mode=full) | [**Qovaryx**](https://jehorizon.com/qovaryx/) ([🪟 Open in Store](https://apps.microsoft.com/detail/9PM4GV91FGFC?launch=true&mode=full)) · [**PyRe GPU**](https://github.com/jarvist0254/pyre-gpu) ([🪟 Open in Store](https://apps.microsoft.com/detail/9MZPG0LSZS31?launch=true&mode=full)) | [**JE Horizon Research Hub**](https://github.com/jarvist0254/research) |
| [**Herizon Linux** *(Debian 13 + Offline AI)*](https://github.com/jarvist0254/herizon-linux) | [**OmniHorizon CRM**](https://github.com/jarvist0254/omnihorizon-crm) ([🪟 Open in Store](https://apps.microsoft.com/detail/9NJSG0QJ7WCF?launch=true&mode=full)) · [**ContractorDesk**](https://github.com/jarvist0254/contractordesk) ([🪟 Open in Store](https://apps.microsoft.com/detail/9NZQV4GSJTJH?launch=true&mode=full)) | [**Hugging Face (`tjarvis91`)**](https://huggingface.co/tjarvis91) |
| [**The Harness & J-Link** *(Patent Pending)*](https://github.com/jarvist0254/the-harness) | [**FilePerch**](https://github.com/jarvist0254/fileperch) ([🪟 Open in Store](https://apps.microsoft.com/detail/9NQXV7HD0MMX?launch=true&mode=full)) · [**CutoverCheck**](https://github.com/jarvist0254/cutovercheck) ([🪟 Open in Store](https://apps.microsoft.com/detail/9MWGM28H0KZC?launch=true&mode=full)) · [**RevLatch**](https://github.com/jarvist0254/revlatch) ([🪟 Open in Store](https://apps.microsoft.com/detail/9MTLXPDK0LLR?launch=true&mode=full)) · [**ScopeStamp**](https://github.com/jarvist0254/scopestamp) ([🪟 Open in Store](https://apps.microsoft.com/detail/9NGKPNG4KC03?launch=true&mode=full)) · [**Wittlet**](https://github.com/jarvist0254/wittlet) ([🪟 Open in Store](https://apps.microsoft.com/detail/9PD8F625136L?launch=true&mode=full)) | [**Qovaryx Archive (`Qovaryx`)**](https://huggingface.co/Qovaryx) · [**Portfolio**](https://jarvist0254.github.io) |

</div>
<!-- /jeh-ecosystem-nav -->
