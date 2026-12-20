# The human genome is not a straight family tree

**Research entry 01 · Illustrative computational exercise on synthetic data**

## Source

Green et al. (2010). A draft sequence of the Neandertal genome. *Science*. https://doi.org/10.1126/science.1188021

## Research motivation

For a long time, an ancient human fossil could tell us about anatomy but could not independently reveal every relationship between populations. A draft Neandertal genome made it possible to ask whether extinct human groups had contributed genetic material to living people. The answer changed how we imagine human evolution.

## Methods and evidence

The team recovered and compared ancient sequences from three Neandertal individuals to genomes of present-day humans. They examined patterns of shared genetic variation and evaluated whether those patterns fit a simple population tree or a history that included gene flow.

## Finding

The results supported gene flow between Neandertals and ancestors of many non-African populations. This does not mean every present-day person has the same ancestry or that an ancient individual is genetically identical to an entire population. It shows that the history of human groups includes interactions that a clean branching diagram can obscure.

## Critical appraisal

Ancient sequences are incomplete and susceptible to damage and contamination. Population structure, model assumptions and the choice of comparison populations matter. A genetic signal is evidence about population history, not an identity label or measure of human value.

## Computational or methodological companion

Illustrate the D statistic using invented counts of two discordant patterns. The generated value is not an estimate of Neandertal ancestry.

**Evidence classification:** Fictional teaching data — not original paper measurements.

![Generated analysis chart](chart.png)

### Reproduce the companion

From this folder, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis.py
```

Files: `data.json` (inputs and provenance), `analysis.py` (runnable demonstration), `analysis.ipynb` (editable notebook), `results.csv` and `chart.png` (generated outputs). The Python script was executed; the notebook is supplied as equivalent source. This is not a full paper reproduction. No experimental results, model improvements, clinical predictions or patient-level findings are claimed.

## Next research question

The most interesting lesson is methodological: competing evolutionary stories must make different predictions about genetic variation. I would like to understand how statistics distinguish those stories before moving on to more complicated ancient-genome datasets.

## Publication links

Add the URL of your matching Medium article after publication. Keep this as a paper-review and educational-analysis entry rather than presenting it as original scientific research.

