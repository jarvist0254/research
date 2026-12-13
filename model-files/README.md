# JE Horizon Research model files

Use this December 13, 2026 snapshot to identify the files behind a model name. The table links to pinned Hugging Face revisions. [manifest.json](manifest.json) records exact byte counts and SHA-256 values from Hub LFS metadata for 39 files in 28 public repositories. The sizes below sum the listed files, including reference tensors where present. They exclude tokenizer files, configuration and runtime overhead.

## Check a local copy

Save [verify.py](verify.py) and [manifest.json](manifest.json) side by side. With Python 3.10 or later, pass the repository ID and the directory that holds the files under their original names. For example, to check both SCOPE shards from this folder, run

```sh
python verify.py tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB /path/to/shards
```

The script reads one MiB at a time. It exits with zero only when every listed file for that repository matches. It ignores extra files and never loads tensors or runs model code. A missing shard, a Git LFS pointer or a different revision can cause a mismatch. Compare the revision before replacing any file.

A matching digest establishes agreement with the recorded metadata. It says nothing about training quality, safe deserialization or licensing. Check the pinned card for usage terms and required software. The snapshot was assembled from metadata without downloading all weights.

## Choose a checkpoint

- Qovaryx scratch bases contain randomly initialized weights for training experiments. The experimental v3 architecture is also untrained.
- The Q-series 50M Sovereign repositories preserve exploratory specialist checkpoints. Their names describe intended tasks. They do not establish production accuracy.
- The GGUF and LookAtMyQuant releases are conversions of existing models. A smaller file can still use more memory or take longer to run. See the [CPU comparison](../lookatmyquant-cpu/) and [SCOPE evaluation](../scope-quant/).

| Repository at recorded revision | Revision | Files | Bytes |
|---|---|---:|---:|
| [tjarvis91/Llama-3.2-1B-Instruct-quanted](https://huggingface.co/tjarvis91/Llama-3.2-1B-Instruct-quanted/tree/586c93e665ae6455eb23aa0e072b016459665c4b) | `586c93e665` | 2 | 620,992,236 |
| [tjarvis91/Q-CmdSafe-50M-Sovereign](https://huggingface.co/tjarvis91/Q-CmdSafe-50M-Sovereign/tree/4c2e952ad3a7ea06f874b86e422b0f28bdbbbdcc) | `4c2e952ad3` | 1 | 214,021,799 |
| [tjarvis91/Q-Coder-50M-Sovereign](https://huggingface.co/tjarvis91/Q-Coder-50M-Sovereign/tree/1ab7bb9233e4ea5cb6fa85ea582ffc5fe98501d8) | `1ab7bb9233` | 1 | 214,021,799 |
| [tjarvis91/Q-DocCite-50M-Sovereign](https://huggingface.co/tjarvis91/Q-DocCite-50M-Sovereign/tree/0b864e9eb0ee6dc4df462fe53cec9b2f16c18894) | `0b864e9eb0` | 1 | 214,021,863 |
| [tjarvis91/Q-FinCite-50M-Sovereign](https://huggingface.co/tjarvis91/Q-FinCite-50M-Sovereign/tree/8609051a0b47ea3d0d63a319a1b056cf4563dadb) | `8609051a0b` | 1 | 214,021,863 |
| [tjarvis91/Q-Invoice-50M-Sovereign](https://huggingface.co/tjarvis91/Q-Invoice-50M-Sovereign/tree/cb31d6e6df97d350833114c1c97f0fa980473bd3) | `cb31d6e6df` | 1 | 214,021,799 |
| [tjarvis91/Q-Meeting-50M-Sovereign](https://huggingface.co/tjarvis91/Q-Meeting-50M-Sovereign/tree/85a165e265b3ab239eddf7b963a9ca5bcc55fd19) | `85a165e265` | 1 | 214,021,863 |
| [tjarvis91/Q-RAG-50M-Sovereign](https://huggingface.co/tjarvis91/Q-RAG-50M-Sovereign/tree/0788ce8f09adb70237e4530cb1e1ee7f5c488582) | `0788ce8f09` | 1 | 214,021,799 |
| [tjarvis91/Q-SheetExtract-50M-Sovereign](https://huggingface.co/tjarvis91/Q-SheetExtract-50M-Sovereign/tree/7ea5326c6101d7ad66e0f162d7cdeb317d211ee5) | `7ea5326c61` | 1 | 214,021,799 |
| [tjarvis91/Q-ToolCall-50M-Sovereign](https://huggingface.co/tjarvis91/Q-ToolCall-50M-Sovereign/tree/3bdbe48b063b9c5adecd02731430e7fc54415ff4) | `3bdbe48b06` | 1 | 214,021,863 |
| [tjarvis91/Q-Triage-50M-Sovereign](https://huggingface.co/tjarvis91/Q-Triage-50M-Sovereign/tree/a9560404aacdd78cd0ead3d53e5501fd34d77d9f) | `a9560404aa` | 1 | 214,021,799 |
| [tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted](https://huggingface.co/tjarvis91/Qwen2.5-Coder-1.5B-Instruct-quanted/tree/3334dc22481bf8236bea3896370a654394446e59) | `3334dc2248` | 2 | 595,520,144 |
| [tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB](https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ3_M-2.00GB/tree/916dc436f4563e69aa59e4927239268427f89051) | `916dc436f4` | 1 | 2,003,445,248 |
| [tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB](https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-JEH-IQ4_XS-2.27GB/tree/9dfc5ec3bdc8040e356070cdf9ddd4dfd404fc11) | `9dfc5ec3bd` | 1 | 2,270,750,208 |
| [tjarvis91/Qwen3-4B-Instruct-2507-quanted](https://huggingface.co/tjarvis91/Qwen3-4B-Instruct-2507-quanted/tree/2fe3379d43591eecd58ca264bfd1dd2749314362) | `2fe3379d43` | 1 | 1,200,402,152 |
| [tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB](https://huggingface.co/tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB/tree/2ee40bf68f77390642c674b99d1311993ec0547d) | `2ee40bf68f` | 2 | 17,379,299,808 |
| [tjarvis91/qovaryx-1b-scratch-base](https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base/tree/e502ff3d4c5d5f1768ba73ebab3fcb03eb1789d7) | `e502ff3d4c` | 1 | 2,137,363,454 |
| [tjarvis91/qovaryx-1b-scratch-base-v2](https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2/tree/2a018b88ae12ff98519cb8d8083edc5185e78f23) | `2a018b88ae` | 1 | 4,019,105,176 |
| [tjarvis91/qovaryx-350m-scratch-base](https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base/tree/b940feb926d31541c72fece6383613a4c1a3192b) | `b940feb926` | 1 | 692,864,083 |
| [tjarvis91/qovaryx-350m-scratch-base-v2](https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2/tree/456c73572f2b044bc63d7f3d606e6731a727f9f7) | `456c73572f` | 1 | 1,381,453,368 |
| [tjarvis91/qovaryx-3b-scratch-base](https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base/tree/bd1d77a08d4250503d762a1945303613008cdfb2) | `bd1d77a08d` | 1 | 6,133,493,555 |
| [tjarvis91/qovaryx-3b-scratch-base-v2](https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2/tree/997d107e72953f24f38941314bf38ab3814fdab4) | `997d107e72` | 1 | 5,755,970,480 |
| [tjarvis91/qovaryx-50m-scratch-base](https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base/tree/faf8b07de977084cfa398d419a9bed1e759e568c) | `faf8b07de9` | 1 | 126,343,459 |
| [tjarvis91/qovaryx-50m-scratch-base-v2](https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2/tree/0c538c68781bb34234eb266af8a98cdeb15c9a44) | `0c538c6878` | 1 | 200,246,384 |
| [tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental](https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental/tree/324fa1d701d6228cc81052182fe00434efa259ce) | `324fa1d701` | 1 | 4,001,894,504 |
| [tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental](https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental/tree/59b3012825fd7f6b216ac3716c18655ae659d121) | `59b3012825` | 1 | 11,977,385,304 |
| [tjarvis91/vfai-x-3.5-9b-options](https://huggingface.co/tjarvis91/vfai-x-3.5-9b-options/tree/e90a4637a85d4a48b4e2b976f3cf8fd420f6c9e5) | `e90a4637a8` | 4 | 18,819,721,120 |
| [tjarvis91/vfaix-vpa-options-trader](https://huggingface.co/tjarvis91/vfaix-vpa-options-trader/tree/4d2150da5ca2dbb4e0b39738d3470089681a482d) | `4d2150da5c` | 6 | 18,819,720,488 |
