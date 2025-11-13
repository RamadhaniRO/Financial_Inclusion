# Implementation Plan: Financial Inclusion Prediction System

**Branch**: `001-ml-pipeline` | **Date**: 2025-11-13  
**Spec**: `.specify/memory/constitution.md` (v1.0.0)  
**Competition**: Zindi - Financial Inclusion in Africa

## Summary

This plan outlines the complete machine learning pipeline implementation for predicting bank account ownership in Africa. The project follows a structured progression from exploratory analysis through hyperparameter tuning and ensemble methods, governed by 7 core principles covering code quality, testing, modeling discipline, and submission rigor.

The implementation will transform raw demographic/socioeconomic data into production-ready predictions through reproducible, well-tested modules aligned with the project constitution.

---

## Technical Context

**Language/Version**: Python 3.9+  
**Primary Dependencies**: scikit-learn, pandas, numpy, XGBoost, LightGBM, Optuna  
**Storage**: CSV files (training/test data), pickle/joblib (model artifacts)  
**Testing**: pytest with >70% coverage threshold for critical modules  
**Target Platform**: Local development + Jupyter notebooks for exploration  
**Project Type**: Single-project ML pipeline (monolithic structure under `src/financial_inclusion/`)  
**Performance Goals**: Model accuracy >95%, AUC-ROC >0.95 on test set  
**Constraints**: Reproducible from seed, no data leakage, submission format validated  
**Scale/Scope**: ~33,610 training samples, ~10,087 test samples, 13 input features

---

## Constitution Check

**Gate: MUST pass before Phase 0 research.**

The following principles MUST be validated during implementation:

✅ **I. Code Quality**: PEP 8, type hints, docstrings required for all modules  
✅ **II. Testing Standards**: Unit tests for data/preprocessing/features/models + integration tests  
✅ **III. Modeling Principles**: Baseline-first progression, reproducibility gates  
✅ **IV. EDA**: Reproducible notebooks, decision documentation  
✅ **V. Feature Engineering**: Domain-specific features, registry, collinearity checks  
✅ **VI. Hyperparameter Tuning**: Stratified K-Fold, experiment tracking, ensemble discipline  
✅ **VII. Submission**: Format validation, artifact persistence, reproducibility proof  

**Pre-Phase 1 Checklist**:
- [ ] Code style tooling configured (`black`, `flake8`)
- [ ] Type hints framework established (use `typing` module standard library)
- [ ] Testing framework ready (`pytest` configured)
- [ ] Git workflow (branch strategy, commit message template)

---

## Project Structure

### Documentation (this feature)

```text
.specify/
├── memory/
│   └── constitution.md              # Project governance (7 principles)
├── templates/
│   ├── plan-template.md
│   ├── spec-template.md
│   └── tasks-template.md
├── plan.md                          # THIS FILE
├── spec.md                          # Feature specification (user stories P1-P3)
├── research.md                      # Phase 0 findings
└── data-model.md                    # Phase 1 design
```

### Source Code (repository root)

```text
src/financial_inclusion/
├── __init__.py
├── runner.py                        # Main CLI entry point
├── data_loader.py                   # Data loading & validation
├── preprocessor.py                  # Data cleaning, normalization
├── feature_engineer.py              # Feature creation & registry
├── models.py                        # Model training wrappers
├── hyperparameter_tuner.py          # CV-based optimization
├── ensemble.py                      # Ensemble orchestration
├── evaluator.py                     # Metrics & validation
├── submission.py                    # Submission format & validation
├── config.py                        # Configuration & constants
├── logger.py                        # Structured logging
└── utils.py                         # Shared utilities

tests/
├── __init__.py
├── unit/
│   ├── test_data_loader.py          # Data loading tests
│   ├── test_preprocessor.py         # Preprocessing tests
│   ├── test_feature_engineer.py     # Feature engineering tests
│   └── test_models.py               # Model wrapper tests
├── integration/
│   └── test_pipeline_e2e.py         # End-to-end pipeline (sample subset)
└── conftest.py                      # pytest fixtures

notebooks/
├── StarterNotebook.ipynb            # Initial EDA (existing)
├── 01_eda_analysis.ipynb            # Reproducible EDA notebook
├── 02_feature_exploration.ipynb     # Feature engineering exploration
└── 03_model_comparison.ipynb        # Model performance comparison

Files/Data/
├── Train.csv                        # Training data (33,610 rows)
├── Test.csv                         # Test data (10,087 rows)
├── VariableDefinitions.csv          # Feature documentation
└── SampleSubmission.csv             # Submission format template

Files/
├── artifacts/                       # (TO CREATE) Trained models
│   ├── baseline_model.pkl
│   ├── xgboost_model.pkl
│   └── ensemble_model.pkl
├── experiments/                     # (TO CREATE) Experiment tracking CSV
│   └── experiment_log.csv
└── submissions/                     # (TO CREATE) Submission files
    └── final_submission.csv
```

**Structure Decision**: Single-project monolithic structure under `src/financial_inclusion/` with clear module separation (data → preprocessing → features → models → ensemble → submission). Aligns with Python ML best practices and Spec Kit conventions. Tests mirror source structure.

---

## Complexity Tracking

**No constitution violations anticipated.** This plan fully adheres to all 7 principles.

---

## Key Dependencies

### Existing (`requirements.txt`)
- pandas ≥ 1.3.0 — Data manipulation
- numpy ≥ 1.21.0 — Numerical computing
- scikit-learn ≥ 1.0.0 — ML algorithms, preprocessing
- jupyterlab ≥ 3.0.0 — Interactive notebooks

### To Add
- black ≥ 22.0.0 — Code formatting
- flake8 ≥ 4.0.0 — Linting
- pytest ≥ 7.0.0 — Unit testing
- pytest-cov ≥ 3.0.0 — Coverage reporting
- xgboost ≥ 1.5.0 — Gradient boosting
- lightgbm ≥ 3.3.0 — Fast gradient boosting
- optuna ≥ 2.10.0 — Hyperparameter optimization
- imbalanced-learn ≥ 0.8.0 — Class imbalance handling

---

## Development Workflow

### Git & Branching

- **Main branch**: `main` (stable, production-ready)
- **Feature branch**: `001-ml-pipeline` (active development)
- **Commit format**: `type(scope): description` (e.g., `feat(models): add xgboost wrapper`)
  - Types: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`
  - Scopes: `data`, `models`, `features`, `pipeline`, `config`, `ci`
- **PR requirement**: At least one review before merge; all tests must pass

### Code Quality Gates

- **PEP 8**: `flake8 src/ tests/` must pass
- **Formatting**: `black src/ tests/` must pass
- **Type hints**: All public functions in `src/` MUST have type annotations
- **Docstrings**: All modules and public functions (Google style)
- **Testing**: `pytest tests/ --cov=src/financial_inclusion --cov-fail-under=70` must pass

### Versioning

- **Model artifacts**: Versioned by git commit hash in metadata
- **Data snapshots**: Tracked by date in experiment log
- **Submission artifacts**: Tagged with datetime and commit hash

---

## Data Specification & Assumptions

### Input Features (13 total)

**Demographic**:
- `country` (categorical): 5 African countries (Kenya, Rwanda, Tanzania, Uganda, South Africa estimated)
- `year` (numeric): Survey year (2016-2018 range estimated)
- `location_type` (categorical): Binary (Rural/Urban)
- `age_of_respondent` (numeric): Age in years (18-100 range estimated)
- `gender_of_respondent` (categorical): Binary (Male/Female)

**Household**:
- `household_size` (numeric): 1-20 members estimated
- `relationship_with_head` (categorical): 5-10 categories estimated

**Socioeconomic**:
- `education_level` (categorical): 5-10 levels (No formal, Primary, Secondary, Tertiary, etc.)
- `job_type` (categorical): 10-15 employment types
- `marital_status` (categorical): 5-7 categories
- `cellphone_access` (categorical): Binary (Yes/No)
- `has_mobile_money` (binary): 0/1
- `has_internet_access` (categorical): Binary (Yes/No) — **Potential data leakage flag**

### Target Variable
- `bank_account` (binary): 0 (No account) / 1 (Has account)

### Data Quality Assumptions
- Missing values handled via domain-specific imputation (not mean/median alone)
- Categorical cardinality manageable with target encoding (high cardinality) or one-hot (low cardinality)
- Balanced sampling across countries (stratify by country in CV splits)
- No temporal leakage (train/test split by time or random stratified)

---

## Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| Class imbalance | Stratified K-Fold CV, SMOTE if needed, class weights in models |
| High categorical cardinality | Target encoding for cardinality >10, one-hot for <10 |
| Data leakage | Separate train/test preprocessing, no test set statistics in feature engineering |
| Overfitting on CV | Early stopping in XGBoost/LightGBM, regularization (L1/L2), ensemble diversity |
| Reproducibility failure | Fixed RANDOM_STATE=42, persist seed/CV split indices in experiment log |
| Submission format errors | Validation function, unit test for format, blocking gate before output |

---

## Next Steps (for Speckit)

1. **Phase 0 (Research)**: Exploratory data analysis, feature scoping, data quality assessment
   - Outputs: `research.md`, EDA notebooks, summary statistics

2. **Phase 1 (Design)**: Data model, API contracts, task breakdown
   - Outputs: `data-model.md`, module signatures, test stubs

3. **Phase 2 (Implementation)**: Build modules per constitution principles
   - Outputs: `src/` modules, `tests/` unit/integration tests

4. **Phase 3 (Validation)**: End-to-end testing, hyperparameter tuning, ensemble building
   - Outputs: Trained models, experiment log, final submission

---

## References

- **Constitution**: `.specify/memory/constitution.md` (7 core principles)
- **Spec**: `.specify/spec.md` (user stories P1-P3)
- **Data**: `Files/Data/*.csv`
- **Starter**: `notebooks/StarterNotebook.ipynb`
- **Config**: `src/financial_inclusion/config.py` (TO CREATE)

---

**Plan Version**: 1.0.0 | **Created**: 2025-11-13 | **Branch**: `001-ml-pipeline`
