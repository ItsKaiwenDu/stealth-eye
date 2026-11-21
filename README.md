![Banner](assets/banner.png)

# Stealth-Eye: Behavioral Fingerprinting for Anonymous AI Models

> A reproducible toolkit for behavioral fingerprinting of anonymous AI model endpoints using paired-prompt stylometry, reference-only normalization, and bootstrap stability controls.

> **Python 3.9+** · NumPy · Matplotlib · OpenRouter · OpenAI-Compatible APIs

[![CI](https://github.com/ItsKaiwenDu/Stealth-Model-Fingerprint-Lab/actions/workflows/ci.yml/badge.svg)](https://github.com/ItsKaiwenDu/Stealth-Model-Fingerprint-Lab/actions/workflows/ci.yml)

---

## What is Stealth-Eye

### Problem

When new models appear behind opaque API endpoints, you cannot inspect weights, training data, or provider infrastructure. The only observable signal is output behavior under controlled prompts.

### Solution

**Stealth-Eye** lets you test any unknown stealth model (`xyz`, `abc`, etc.) against candidate reference models under identical prompts:

- **460 Deterministic Features**: Computes hashed character n-grams, function-word rates, structural measures, discourse-marker rates, punctuation rates, and morphology measures.
- **Reference-Only Normalization**: Standardizes features, removes prompt main effects, and constructs centroids using reference model outputs only (zero target data leakage).
- **Separability Controls**: Evaluates reference leave-one-prompt-out accuracy to confirm candidates are distinguishable before ranking target.
- **Bootstrap Stability**: Runs 4,000 prompt resamples to compute bootstrap win rates and verify ranking robustness.

> [!NOTE]
> Stealth-Eye gives a **relative ranking** among candidates in `manifest.csv`. Stylometric proximity shows similar writing behavior, not proof of shared weights or backend identity.

---

## Getting Started

Stealth-Eye requires **Python 3.9+** with `numpy` and `matplotlib`.

### 1. Installation

```bash
# Clone repository
git clone https://github.com/ItsKaiwenDu/Stealth-Model-Fingerprint-Lab.git
cd Stealth-Eye

# Install dependencies
pip install -r script/requirements.txt
```

### 2. API Keys *(Optional, for Automated Collection)*

```bash
# For OpenRouter
export OPENROUTER_API_KEY='your-openrouter-api-key'

# For OpenAI or compatible endpoints
export PROVIDER_API_KEY='your-provider-api-key'
```

### 3. Run a Study

Follow this workflow to fingerprint any new target model against reference candidates (see [`protocol.md`](protocol.md) for full step-by-step guidance):

1. **Scaffold a new study directory**:
   ```bash
   python3 script/new_study.py data/my-stealth-study
   ```
2. **Configure candidates & prompts** in `data/my-stealth-study/`:
   - `manifest.csv`: Set 1 target model (`xyz`) and 2+ reference candidates (`candidate_a`, `candidate_b`, ...).
   - `models.json`: Map each source ID to its API model string and generation parameters.
   - `prompts.md`: Define prompts (minimum 8 for screening, 20+ recommended; prompt bank available in [`data/prompts.md`](data/prompts.md)).
3. **Collect model responses**:
   ```bash
   python3 script/collect_chat_completions.py \
     --study data/my-stealth-study \
     --all-prompts \
     --all-sources \
     --workers 4
   ```
4. **Validate & run analysis**:
   ```bash
   python3 script/analyze.py --study data/my-stealth-study validate
   python3 script/analyze.py --study data/my-stealth-study run
   ```

All generated tables, predictions, and visualization charts are written to `data/my-stealth-study/results/`.

---

## Repository Layout

```text
Stealth-Eye/
├── assets/        # Repository visual assets
├── data/          # Starter study template and master 30-prompt bank
├── example/       # Preserved case study (ox-alpha) data, logs, and results
├── script/        # CLI tools for scaffolding, collection, and stylometry analysis
├── tests/         # Lightweight smoke tests for CLI and feature extraction
├── LICENSE        # MIT License
├── PROOF.md       # Ox Alpha -> GLM-5.3-Flash proof-of-concept results
├── protocol.md    # Step-by-step testing and attribution protocol guide
└── README.md
```

---

## Proof of Concept

### Ox Alpha → GLM 5.3 Flash

During initial experimentation, Stealth-Eye was piloted against OpenRouter's anonymous `stealth/ox-alpha` endpoint prior to public release of **GLM-5.3-Flash**. The stylometry screen ranked GLM-5.3 first with **11 / 11 prompt votes** and a **100.0% bootstrap win rate** (4,000 runs), which was later confirmed when ZhipuAI announced GLM-5.3-Flash.

See [`PROOF.md`](PROOF.md) in repository root for full results table, similarity chart, and methodological notes.

---

## License

This project is licensed under MIT License. See [`LICENSE`](LICENSE) for details.
