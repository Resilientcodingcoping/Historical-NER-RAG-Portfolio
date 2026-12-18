# Structured Retrieval for Improved Named Entity Recognition with LLMs in Historical Corpora

**Bachelor thesis, LMU Munich · 2026**

This project investigates how external person information and candidate-level retrieval affect LLM-based named entity recognition (NER) in historical German texts. It compares four approaches, evaluates errors on annotated examples, and reports performance using custom Python evaluation functions.

This public portfolio edition contains an adapted Jupyter notebook with fictional demonstration data and the original **aggregate thesis results**. The two datasets and their results are deliberately kept separate.

## Research question and methods

How does the integration of a small person lexicon into LLM prompts affect recognition of target person entities?

| Method | Implementation |
| --- | --- |
| spaCy baseline | German spaCy model; extract PER entities |
| Zero-shot prompting | GPT-4o-mini without lexicon context |
| Naive RAG (full-lexicon context) | GPT-4o-mini receives the entire mini lexicon in the prompt |
| Structured prompting | spaCy candidates, string-similarity retrieval (top 2, threshold 0.75), LLM-based PER/NON-PER classification |

The thesis benchmark comprises **24 positive pilot sentences**, **6 negative examples**, a **10-person lexicon**, and **71 gold target-person labels** across the positive pilot set. The task is constrained to the annotated target persons, rather than unrestricted person NER.

## Original thesis results

These values come from the original submitted experiment, **not** the synthetic demonstration. Corpus-level micro averages are the principal evaluation measure.

| Method | TP | FP | FN | Precision | Recall | Micro F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Naive RAG | 70 | 8 | 1 | 0.897 | 0.986 | **0.940** |
| Zero-shot | 64 | 12 | 7 | 0.842 | 0.901 | 0.871 |
| Structured prompting | 60 | 10 | 11 | 0.857 | 0.845 | 0.851 |
| spaCy | 55 | 11 | 16 | 0.833 | 0.775 | 0.803 |

![Original thesis micro F1 scores for the four compared methods](figures/figure_pilot_micro_f1.png)

On this small pilot, the full-lexicon method achieved a micro F1 of 0.940, compared with 0.871 for zero-shot prompting and 0.803 for spaCy. This represents gains of 6.9 and 13.7 percentage points respectively, based on the reported rounded values. The structured candidate pipeline was less effective than full-lexicon prompting; missed candidates and retrieval/normalization errors can limit its recall. All three LLM methods returned empty predictions on the six negative examples; spaCy produced one false positive.

The result files include [micro scores](results/pilot_micro_results_table.csv), [sentence-level macro scores](results/pilot_macro_results_table.csv), and [negative-subset scores](results/negative_results_table.csv). The original PDF figures are also available in `figures/`.

## Repository guide

```text
historical-ner-rag/
  README.md
  requirements.txt
  .gitignore
  data/
    synthetic_examples.json
  notebooks/
    historical_person_ner_rag_demo.ipynb
  results/
    pilot_micro_results_table.csv
    pilot_macro_results_table.csv
    negative_results_table.csv
  figures/
    figure_pilot_micro_f1.pdf
    figure_pilot_micro_f1.png
    figure_pilot_macro_f1.pdf
    figure_negative_fp.pdf
  scripts/
    verify_reported_results.py
```

## Quick start

You can inspect the notebook directly on GitHub: [open the demonstration notebook](notebooks/historical_person_ner_rag_demo.ipynb). The historical score tables and figures do not require API access.

### 1. Verify the reported aggregate metrics (no API key)

From the repository root, run:

```bash
python3 scripts/verify_reported_results.py
```

This standard-library helper checks the arithmetic consistency of the saved micro scores and negative-subset aggregates; it does not rerun or independently validate the model predictions.

### 2. Run the synthetic demo (optional, live API calls)

Python 3.12 is recommended. Open a terminal in the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m spacy download de_core_news_sm
python -m jupyterlab
```

On Windows, activate with `.venv\Scripts\activate` instead. Open `notebooks/historical_person_ner_rag_demo.ipynb` and execute cells from top to bottom. Set `OPENAI_API_KEY` in your environment beforehand, or supply your key through the notebook's hidden prompt. The API calls may incur charges; do not commit credentials. The demo outputs are written to `local_outputs/synthetic_demo/` (ignored by Git).

The original experiment used GPT-4o-mini, temperature 0, and a German spaCy model (`de_core_news_sm`; 3.8.0 in the recorded installation output). Exact API behavior can change over time, even at temperature 0. The demo contains six positive and three negative **fictional** examples with four fictional lexicon entries. Its scores are not comparable to the historic benchmark.

## Evaluation scope and limitations

* The experiment is a small proof of concept, not a generalizable NER benchmark.
* Gold annotations cover a constrained set of target persons. Predictions of other real people can count as false positives.
* Precision, recall and F1 use canonicalized entity sets per sentence, not standard span-level NER; repeated mentions are merged.
* The full-lexicon context baseline is not query-specific retrieval. The structured system depends on spaCy candidate recall. The original positive and negative pipelines use slightly different candidate deduplication and lexicon-form matching.
* Exact-string/alias normalization is limited, especially for inflected names and combined spans. The original JSON parsing is also sensitive to malformed LLM outputs; in the submitted implementation, parse failures can yield empty predictions.
* The aggregate historical results are retained unchanged. The original OCR text, person register, lexicon, sentence-level annotations, and raw model outputs are excluded because their redistribution permissions have not been established here. Consequently, this public edition cannot fully reproduce the original benchmark.

## Source, authorship and portfolio adaptation

The original experiments used historical German source material from Martin K. Bachstein (1974), *Wenzel Jaksch und die sudetendeutsche Sozialdemokratie*, volume 29 of *Veröffentlichungen des Collegium Carolinum*, R. Oldenbourg, München and Wien. No excerpts from that work are included here.

As documented in the submitted supplementary README, the initial code structure for the four compared methods was generated with ChatGPT and then checked, adapted, and extended for the thesis experiments. The negative-subset evaluation, result aggregation, final tables and figures were added for the thesis.

This post-submission portfolio adaptation was prepared with AI assistance: it substitutes fictional data, removes saved notebook outputs, adds documentation and safe output paths, and includes an aggregate-score verification helper. The central prompt, retrieval and evaluation logic is retained from the submitted notebook. The original thesis code and its saved research results remain unchanged. The fictional demo and verification helper are not part of the submitted thesis.

No open-source license is specified here; any redistribution or licensing decision is left to the author after reviewing third-party rights.
