<<<<<<< HEAD
# Climate Risk Health Prediction Challenge

A cleaned Zindi competition solution using CatBoost (13 features), TabPFN V2 (age/time regime features), and ExtraTrees (same regime features). Geographic groups merge location names sharing coordinates. Five-fold stratified grouped CV; CatBoost and TabPFN use seeds 0, 1, 2; ExtraTrees uses seed 2. The final blend is 52% CatBoost, 28% TabPFN, 20% ExtraTrees, followed by an empirical age/time adjustment (+0.12 for ages 51–70 after July 2017, with a 0.48 eligibility gate). Final binary threshold is 0.5. The adjustment is tuned on OOF data and is not a clinically validated rule. The score is 0.6 F1 + 0.4 ROC-AUC.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m pytest
python run.py --data-dir data --output-dir outputs
```

CUDA is required by the original CatBoost and TabPFN configuration. TabPFN V2 weights and any required access/license must be available. Dependencies are not pinned because the original environment was not recorded; compatibility must be checked. GPU training is not guaranteed bitwise deterministic.

## Kaggle

Upload this source as a private dataset or clone your repository into a GPU-enabled notebook. Attach authorized competition files and set the data path in the notebook. Enable internet if needed for dependencies/model weights and permitted by competition rules. Do not publish the raw data or prediction artifacts unless allowed.

## Results

`results/metrics.csv` contains metrics recalculated from the original saved OOF checkpoint, not a new training run. The final checkpoint blend and gate were verified against the original submission. The filename of the archived champion suggests a public score of 0.844390180, but this is not independently verified. OOF results are selection-biased because many experiments used the same folds. The cleaned training pipeline has not been run end-to-end on GPU.

## Attribution

Derived from the supplied Zindi starter notebook and subsequent experiments. Review competition and TabPFN licensing before public release. No raw competition data, cached weather files, predictions or model weights are included.
=======
# climate-risk-health-prediction
Geographically robust climate-sensitive mortality classification using CatBoost, TabPFN, ExtraTrees, temporal feature engineering, and stratified grouped cross-validation for the Zindi Climate Risk Health Prediction Challenge.
>>>>>>> ee0b3c832ed83d8122c50b0b6fa42d7df350b36f
