# Elastic Intelligence: A CPU Study of Neural Connections

Thomas D. Jarvis, Founder, JE Horizon LLC

[Read the full Elastic Intelligence: A CPU Study of Neural Connections paper, methods and reproduction steps](https://jehorizon.com/research/elastic-intelligence/)

Four frozen networks each saw one quadrant of a handwritten digit. On the same 360 test images, nonlinear late fusion reached 98.24% at 0.090 ms per image, while full directed connections at both hidden layers reached 98.06% at 0.292 ms.

| Measurement | Observed |
|---|---:|
| Final-feature fusion accuracy | 98.24% |
| Full directed connections at both hidden layers | 98.06% |
| Frozen probability-average accuracy | 93.61% |

## Check the Study A scores

Save [check_scores.py](check_scores.py) and [paired_counts.csv](paired_counts.csv) in the same folder. Run this command there with Python 3.10 or later. It uses only the standard library and was tested with Python 3.10.11.

```sh
python check_scores.py
```

The same 360 held-out scikit-learn digits were scored with seeds 1101, 1102 and 1103. Each CSV row groups images by how many seeds got each image right under frozen probability averaging (F1), nonlinear final-hidden fusion (F5) and full directed connections (H3). For example, all three seeds in every arm classified 326 images correctly. The counts come from nine saved per-case prediction files.

F1 scored 1,011/1,080, F5 scored 1,061/1,080 and H3 scored 1,059/1,080. H3 minus F5 was −0.185 percentage points. The two extra correct predictions for F5 do not establish an accuracy advantage.

The script keeps the three seeds together for each image and computes the full paired bootstrap distribution by counting the possible sums over 360 draws with replacement. Its central 95% interval is −1.019 to +0.741 percentage points. The paper estimated the interval with 5,000 resamples (seed 20261010), giving −1.11 to +0.74 points. Both intervals include zero. Grouping preserves the full distribution but discards the original image order needed to replay that particular random sample.

This checks score arithmetic on one split. It does not rerun training, validate the underlying labels or measure CPU latency.

## Citation

```bibtex
@techreport{jarvis2026elasticintelligence,
  author = {Jarvis, Thomas D.},
  title = {Elastic Intelligence: A CPU Study of Neural Connections},
  institution = {JE Horizon LLC},
  year = {2026},
  url = {https://jehorizon.com/research/elastic-intelligence/}
}
```

## Attribution

> Thomas D. Jarvis, JE Horizon LLC (https://jehorizon.com)

Original research prose is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use the BibTeX in the Citation section above.
