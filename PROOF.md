# Proof of Concept: Ox Alpha to GLM-5.3-Flash

This repository keeps **Ox Alpha** case study as a real-world test of Stealth-Eye.

Stealth-Eye was run against OpenRouter's anonymous `stealth/ox-alpha` endpoint before **GLM-5.3-Flash** was publicly named. The stylometry screen ranked GLM-5.3 first among all candidates. When ZhipuAI later released GLM-5.3-Flash, it confirmed endpoint was that model.

## Preserved Case Study Results

| Rank | Reference Candidate | Mean Distance | Bootstrap Win Rate (4,000 runs) | Prompt Votes |
|:---:|:---|:---:|:---:|:---:|
| **1** | **GLM-5.3-Flash** | **1.8094** | **100.0%** | **11 / 11** |
| 2 | GLM-5.2 | 1.9363 | 0.0% | 0 / 11 |
| 3 | Gemini 3.7 Flash | 1.9995 | 0.0% | 0 / 11 |
| 4 | GLM-5 | 2.0036 | 0.0% | 0 / 11 |
| 5 | MiMo V2.5 | 2.0116 | 0.0% | 0 / 11 |
| 6 | DeepSeek V4 Flash | 2.0299 | 0.0% | 0 / 11 |
| 7 | MiniMax M3 | 2.0423 | 0.0% | 0 / 11 |

- **Reference Control Accuracy**: 72.7% (confirmed candidates were separable under this prompt set).
- **Outcome**: GLM-5.3 led GLM-5.2 by 6.6% in mean distance, with 11/11 prompt votes and a 100% bootstrap win rate.

![Ox Alpha similarity ranking](example/ox-alpha/results/target_similarity.png)

> [!NOTE]
> All data, logs, and artifacts for this run are in [`example/ox-alpha/`](example/ox-alpha/). See [Case Study Writeup](example/ox-alpha/case_study.md) for full details.

## Caveats

- **Relative Ranking, Not Identity**: Stylometric proximity shows similar writing behavior, not proof of shared weights, fine-tuning, or backend identity.
- **Candidate Universe**: Stealth-Eye only compares models listed in `manifest.csv`. If true model is missing, it returns closest available candidate.
- **Reasoning Controls**: Provider differences in reasoning settings can change output length and style. Log any mismatches in `experiment_log.md`.
