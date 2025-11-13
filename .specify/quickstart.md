# Quickstart: Phase 2 Implementation

**Date**: 2025-11-13  
**Branch**: `001-ml-pipeline`  
**Objective**: Prepare development environment and begin Phase 2 (Implementation)

---

## 1. Pre-Implementation Checklist

### 1.1 Environment Setup

- [ ] Python 3.9+ installed
- [ ] Virtual environment activated (`.venv`)
- [ ] `pip install -r requirements.txt` completed
- [ ] New dependencies installed:
  ```powershell
  pip install black flake8 pytest pytest-cov xgboost lightgbm optuna imbalanced-learn category_encoders
  ```
- [ ] Verify installation:
  ```powershell
  python -c "import pandas, numpy, sklearn, xgboost, lightgbm, optuna, category_encoders; print('All imports OK')"
  ```

### 1.2 Git Setup

- [ ] Feature branch created: `git checkout -b 001-ml-pipeline`
- [ ] Branch tracking set: `git branch -u origin/main 001-ml-pipeline` (or your upstream)
- [ ] Pre-commit hook configured (optional but recommended):
  ```powershell
  # Create .git/hooks/pre-commit
  ```

### 1.3 Code Quality Tools

- [ ] `black` available: `black --version`
- [ ] `flake8` available: `flake8 --version`
- [ ] `pytest` available: `pytest --version`

### 1.4 Data & Paths

- [ ] `Files/Data/Train.csv` exists and readable (33,610 rows)
- [ ] `Files/Data/Test.csv` exists and readable (10,087 rows)
- [ ] `Files/Data/VariableDefinitions.csv` exists
- [ ] `Files/Data/SampleSubmission.csv` exists
- [ ] Create output directories:
  ```powershell
  mkdir -p Files/artifacts
  mkdir -p Files/experiments
  mkdir -p Files/submissions
  ```

---

## 2. Phase 2 Implementation Phases

### Phase 2a: Module Setup & Configuration

**Duration**: 1 day

**Tasks**:
1. Create `src/financial_inclusion/config.py` with constants:
   ```python
   RANDOM_STATE = 42
   TEST_SIZE = 0.2
   CV_FOLDS = 5
   DATA_TRAIN_PATH = "Files/Data/Train.csv"
   DATA_TEST_PATH = "Files/Data/Test.csv"
   ARTIFACTS_PATH = "Files/artifacts"
   EXPERIMENTS_PATH = "Files/experiments"
   SUBMISSIONS_PATH = "Files/submissions"
   ```

2. Create `src/financial_inclusion/logger.py` with logging setup

3. Create `src/financial_inclusion/utils.py` with shared utilities

4. Create test scaffolding:
   ```powershell
   mkdir -p tests/unit tests/integration
   touch tests/__init__.py tests/conftest.py
   touch tests/unit/test_data_loader.py
   touch tests/unit/test_preprocessor.py
   touch tests/unit/test_models.py
   touch tests/integration/test_pipeline_e2e.py
   ```

5. Commit:
   ```powershell
   git add src/ tests/
   git commit -m "chore(config): add config, logger, utils modules and test scaffolding"
   ```

---

### Phase 2b: Data Loading & Validation

**Duration**: 1-2 days

**Create**: `src/financial_inclusion/data_loader.py`

**Key Functions**:
- `load_training_data(path) -> TrainingDataFrame`
- `load_test_data(path) -> TestDataFrame`
- `validate_data(df, expected_shape, expected_columns) -> bool`

**Tests**: `tests/unit/test_data_loader.py`
- Test successful load (correct shape, dtypes)
- Test missing file error
- Test validation failure (wrong shape)
- Test metadata creation

**Code Quality**:
```powershell
black src/financial_inclusion/data_loader.py
flake8 src/financial_inclusion/data_loader.py
pytest tests/unit/test_data_loader.py --cov=src/financial_inclusion/data_loader --cov-fail-under=80
```

**Commit**:
```powershell
git commit -m "feat(data): implement data_loader module with CSV loading and validation"
```

---

### Phase 2c: Data Preprocessing

**Duration**: 2-3 days

**Create**: `src/financial_inclusion/preprocessor.py`

**Key Functions**:
- `fit_transform(train_data, test_data, n_splits, random_state) -> PreprocessedDataFrame`
- `_impute_missing_values(df) -> df`
- `_encode_categorical_features(df) -> df`
- `_normalize_numeric_features(df) -> df`
- `_create_stratified_folds(X, y, n_splits) -> List[Tuple]`

**Strategy** (from research.md):
- Missing numeric: Median by country/location_type
- Missing categorical: Mode by country or target encoding
- Numeric scaling: StandardScaler fit on train only
- Categorical encoding: Target encoding for cardinality >10, ordinal for education_level, binary for 2-class

**Tests**: `tests/unit/test_preprocessor.py`
- Test missing value imputation
- Test categorical encoding
- Test numeric scaling
- Test stratified CV folds
- Test no data leakage (fit train only)

**Code Quality**: Same as above

**Commit**:
```powershell
git commit -m "feat(preprocessing): implement preprocessor with imputation, encoding, scaling, stratified splits"
```

---

### Phase 2d: Feature Engineering

**Duration**: 2-3 days

**Create**: `src/financial_inclusion/feature_engineer.py`

**Key Functions**:
- `fit_engineer(preprocessed_data) -> Dict` (returns engineered features + registry)
- `_create_age_features(df) -> df` (age groups: 18-25, 26-40, 41-60, 60+)
- `_create_household_features(df) -> df` (dependency ratio, large household flag)
- `_create_digital_score(df) -> df` (cellphone + internet + mobile_money)
- `_target_encode_categorical(df, target, feature) -> df`
- `compute_feature_importance(model, feature_names) -> pd.DataFrame`

**Feature Registry**: CSV with columns:
- `original_name`: Source feature
- `engineered_name`: Derived feature
- `transformation`: Type (age_bin, ratio, composite, encoded)
- `cardinality`: Numeric value or categorical count

**Tests**: `tests/unit/test_feature_engineer.py`
- Test age binning
- Test household feature creation
- Test digital score computation
- Test feature registry generation
- Test collinearity check (correlation <0.95)

**Commit**:
```powershell
git commit -m "feat(features): implement feature engineering with domain-specific features and registry"
```

---

### Phase 2e: Model Training

**Duration**: 3-5 days

**Create**: `src/financial_inclusion/models.py`

**Key Functions**:
- `train(preprocessed_data, model_type, hyperparameters) -> TrainedModel`
- `_train_logistic_regression(...) -> TrainedModel`
- `_train_random_forest(...) -> TrainedModel`
- `_train_xgboost(...) -> TrainedModel`
- `_train_lightgbm(...) -> TrainedModel`
- `_evaluate_with_cv(model, X, y, cv_folds) -> Dict` (returns cv_scores, train_score, val_score)

**Model Progression** (Principle III):
1. Baseline: Logistic Regression (target: 75-82% accuracy)
2. Baseline: Decision Tree (target: 78-84%)
3. Advanced: Random Forest (target: 82-88%)
4. Advanced: XGBoost tuned (target: 85-92%)
5. Advanced: LightGBM tuned (target: 85-92%)

**Tests**: `tests/unit/test_models.py`
- Test model training completes without error
- Test output shape (predictions match test set size)
- Test CV scores in valid range [0.0, 1.0]
- Test reproducibility (same seed → same results)
- Test feature importance output

**Commit**:
```powershell
git commit -m "feat(models): implement baseline and advanced model training with CV"
```

---

### Phase 2f: Hyperparameter Tuning

**Duration**: 2-3 days

**Create**: `src/financial_inclusion/hyperparameter_tuner.py`

**Key Functions**:
- `tune(preprocessed_data, model_type, n_trials) -> TrainedModel`
- `_objective_xgboost(trial, X, y, cv_folds) -> float` (Optuna objective)
- `_objective_lightgbm(trial, X, y, cv_folds) -> float`
- `_log_experiment(model_name, hyperparameters, cv_scores, commit_hash) -> None` (to experiment_log.csv)

**Experiment Tracking CSV** (Files/experiments/experiment_log.csv):
- `experiment_id`: Datetime + random suffix
- `model_name`: Model identifier
- `hyperparameters`: JSON string
- `cv_mean`, `cv_std`: Cross-validation metrics
- `cv_scores`: JSON list [fold0_score, fold1_score, ...]
- `accuracy`, `f1`, `auc`: Other metrics
- `timestamp`: ISO datetime
- `git_commit`: Short hash (first 7 chars)
- `random_seed`: 42 (always)

**Tests**: `tests/unit/test_hyperparameter_tuner.py` (optional)
- Test Optuna objective function
- Test experiment logging
- Test CSV format validation

**Commit**:
```powershell
git commit -m "feat(tuning): implement hyperparameter optimization with Optuna and experiment tracking"
```

---

### Phase 2g: Ensemble Building

**Duration**: 1-2 days

**Create**: `src/financial_inclusion/ensemble.py`

**Key Functions**:
- `combine(base_models, strategy, weights) -> EnsembleModel`
- `_voting_ensemble(base_models, weights) -> EnsembleModel`
- `_stacking_ensemble(base_models, meta_learner) -> EnsembleModel` (optional)
- `_auto_weight_models(base_models, val_scores) -> Dict` (inverse variance weighting)

**Ensemble Strategy** (Principle VI):
- Combine: XGBoost (best), LightGBM (best), Random Forest (baseline)
- Strategy: Weighted averaging (inverse variance)
- Constraint: Ensemble AUC > max(base_model_AUC)

**Tests**: `tests/unit/test_ensemble.py`
- Test voting ensemble
- Test weight summing to 1.0
- Test ensemble performance exceeds base models
- Test predictions in [0.0, 1.0]

**Commit**:
```powershell
git commit -m "feat(ensemble): implement ensemble combining via weighted averaging"
```

---

### Phase 2h: Submission Generation

**Duration**: 1 day

**Create**: `src/financial_inclusion/submission.py`

**Key Functions**:
- `generate(ensemble_model, test_data) -> SubmissionFile`
- `_format_submission(unique_id, predictions) -> pd.DataFrame`
- `_validate_submission(submission_df, test_unique_id) -> bool`
- `_save_submission(submission_df, model_name, commit_hash) -> str` (returns filepath)

**Validation** (Principle VII):
- Row count: 10,087
- Columns: ['unique_id', 'bank_account']
- Predictions: [0.0, 1.0]
- unique_id order matches test set
- No missing values

**Metadata**: JSON file alongside CSV
```json
{
  "model_name": "ensemble_voting_001",
  "timestamp": "2025-11-13T15:30:45",
  "git_commit": "abc1234",
  "auc_score": 0.9547,
  "accuracy": 0.9623,
  "ensemble_members": ["xgboost_best", "lightgbm_best", "random_forest"],
  "notes": "Final submission - best performing ensemble"
}
```

**Tests**: `tests/unit/test_submission.py`
- Test format validation (columns, rows, predictions)
- Test unique_id alignment
- Test file save/load
- Test metadata generation

**Commit**:
```powershell
git commit -m "feat(submission): implement submission generation with validation and metadata"
```

---

### Phase 2i: End-to-End Integration Test

**Duration**: 1 day

**Create**: `tests/integration/test_pipeline_e2e.py`

**Test**: Run complete pipeline on sample data (1,000 rows train, 300 rows test)

**Steps**:
1. Load data
2. Preprocess (impute, encode, scale)
3. Engineer features
4. Train baseline model
5. Train XGBoost
6. Create ensemble
7. Generate submission
8. Validate output

**Expected**: Complete pipeline in <30 seconds

**Tests**:
- Pipeline completes without error
- Output shapes correct
- Predictions valid
- Reproducibility: rerun with same seed gives identical results

**Commit**:
```powershell
git commit -m "test(integration): add end-to-end pipeline test"
```

---

## 3. Code Quality Workflow

### 3.1 Before Every Commit

```powershell
# Format all code
black src/ tests/

# Lint all code
flake8 src/ tests/ --max-line-length=100

# Run tests with coverage
pytest tests/ --cov=src/financial_inclusion --cov-fail-under=70 -v

# Type check (optional)
mypy src/financial_inclusion --ignore-missing-imports
```

### 3.2 Pre-Commit Hook (Recommended)

Create `.git/hooks/pre-commit`:
```bash
#!/bin/bash
black src/ tests/ || exit 1
flake8 src/ tests/ || exit 1
pytest tests/ --cov=src/financial_inclusion --cov-fail-under=70 || exit 1
```

Then:
```powershell
chmod +x .git/hooks/pre-commit
```

---

## 4. Module Dependencies

### 4.1 Import Graph

```
data_loader
    ↓
preprocessor
    ↙  ↓  ↘
  models  feature_engineer  (parallel)
    ↓
hyperparameter_tuner
    ↓
ensemble
    ↓
submission
```

**Key**: Feature engineer can run in parallel with models if using separate preprocessed data splits

### 4.2 Shared Dependencies

```python
# All modules import:
import config                    # Constants (RANDOM_STATE, paths)
import logger                    # Logging setup
import utils                     # Shared utilities

# All models import:
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, accuracy_score, f1_score

# Preprocessing imports:
from category_encoders import TargetEncoder
from sklearn.impute import SimpleImputer

# Modeling imports:
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
import lightgbm as lgb
import optuna

# Ensemble imports:
from sklearn.ensemble import VotingClassifier
```

---

## 5. Reproducibility Checklist

- [ ] `RANDOM_STATE = 42` set in config.py
- [ ] All stochastic operations use `random_state` parameter:
  - [ ] `StratifiedKFold(random_state=42)`
  - [ ] `np.random.RandomState(42)` for any numpy operations
  - [ ] `sklearn.ensemble.RandomForestClassifier(random_state=42)`
  - [ ] `xgboost.XGBClassifier(random_state=42, seed=42)`
  - [ ] `lightgbm.LGBMClassifier(random_state=42)`
  - [ ] `Optuna Sampler(seed=42)`

- [ ] All fitted objects saved with metadata:
  - [ ] Git commit hash (via `git rev-parse --short HEAD`)
  - [ ] Timestamp (ISO format)
  - [ ] Random seed (42)
  - [ ] Hyperparameters (for models)

- [ ] CV fold indices persisted:
  - [ ] Saved to JSON during preprocessing
  - [ ] Loaded and used for reproducibility test

- [ ] Experiment log updated:
  - [ ] Every model training logs to CSV
  - [ ] Every hyperparameter tuning trial logged

---

## 6. Testing Strategy

### 6.1 Coverage Targets by Module

| Module | Target | Rationale |
|--------|--------|-----------|
| `data_loader.py` | 85% | CSV loading, validation |
| `preprocessor.py` | 80% | Multiple encoding/scaling strategies |
| `feature_engineer.py` | 75% | Feature creation, registry |
| `models.py` | 80% | Model training, CV |
| `hyperparameter_tuner.py` | 70% | Optuna integration |
| `ensemble.py` | 75% | Voting logic, weight handling |
| `submission.py` | 90% | Format validation, critical |
| **Overall** | **>70%** | Constitution requirement |

### 6.2 Test Organization

```
tests/
├── unit/
│   ├── test_data_loader.py        # 20 tests, ~800 lines
│   ├── test_preprocessor.py       # 25 tests, ~1000 lines
│   ├── test_feature_engineer.py   # 15 tests, ~600 lines
│   ├── test_models.py             # 15 tests, ~700 lines
│   └── test_submission.py         # 10 tests, ~400 lines
├── integration/
│   └── test_pipeline_e2e.py       # 3 tests, ~300 lines
└── conftest.py                    # Shared fixtures (sample data, preprocessed dataframes)
```

---

## 7. Debugging Tips

### 7.1 Missing Values

**Issue**: Unexpected NaNs after preprocessing
- Check: Is imputation strategy applied correctly?
- Solution: Enable debug logging in preprocessor, print missing_value_stats

**Issue**: Different missing values on rerun
- Check: Is random seed set for imputation? (Not needed for deterministic median/mode)
- Solution: Verify no sampling-based imputation is used

### 7.2 Leakage Detection

**Issue**: Test performance much better than train
- Check: Did you fit scaler/encoder on test or combined data?
- Solution: Verify fit only on train, apply to both train and test

**Issue**: Extremely high CV score (>0.99)
- Check: Is has_internet_access or has_mobile_money leaking?
- Solution: Compute correlation with target; evaluate importance

### 7.3 Reproducibility Failure

**Issue**: Different results with same seed
- Check: Is random_state set in all stochastic operations?
- Solution: Grep for `np.random`, `sklearn.*` and add random_state
- Check: Optuna sampler seed set?
- Solution: Use `optuna.samplers.TPESampler(seed=42)`

---

## 8. Performance Optimization Tips

### 8.1 Speed Up Feature Engineering

- [ ] Use `category_encoders.TargetEncoder` (vectorized)
- [ ] Vectorize age binning with `pd.cut()` instead of loops
- [ ] Parallelize: `n_jobs=-1` in sklearn models

### 8.2 Speed Up Hyperparameter Tuning

- [ ] Use `n_jobs=-1` in XGBoost/LightGBM for parallel tree building
- [ ] Reduce `n_trials` for first run (e.g., 10 trials for testing)
- [ ] Use Optuna `pruning` to stop unpromising trials early

### 8.3 Speed Up Ensemble

- [ ] Serialize base models to disk, load for ensemble (saves memory)
- [ ] Use weighted averaging instead of stacking (simpler, faster)

---

## 9. Common Pitfalls

| Pitfall | Prevention |
|---------|-----------|
| Forgetting random_state | Add to config.py as constant, use everywhere |
| Data leakage in scaling | Fit scaler ONLY on train, store fitted object |
| Wrong CV folds | Use StratifiedKFold, not standard KFold |
| Missing validation | Create validate_XXX() function per entity |
| Incomplete logging | Log every model training to experiment_log.csv |
| Submission format error | Create test_submission.py, validate before save |
| Test data shuffle | Don't shuffle test set; preserve original order |
| Forgotten commits | Commit after each major phase (data → preprocessing → models → ...) |

---

## 10. Deliverables Checklist

By end of Phase 2, you should have:

- [ ] `src/financial_inclusion/` with 9 modules (config, logger, utils, data_loader, preprocessor, feature_engineer, models, hyperparameter_tuner, ensemble, submission)
- [ ] `tests/` with >70% coverage
- [ ] `Files/artifacts/` with trained model pickle files
- [ ] `Files/experiments/experiment_log.csv` with tuning history
- [ ] `Files/submissions/submission_*.csv` with final predictions
- [ ] All modules follow Principle I (Code Quality):
  - [ ] PEP 8 compliant (flake8 passes)
  - [ ] Type hints on all public functions
  - [ ] Google-style docstrings
- [ ] All modules have tests per Principle II (>70% coverage)
- [ ] All models reproducible per Principle III (RANDOM_STATE=42, CV indices persisted)
- [ ] EDA notebook created per Principle IV
- [ ] Feature registry created per Principle V
- [ ] Experiment tracking per Principle VI
- [ ] Submission validated per Principle VII

---

## Timeline Estimate

| Phase | Duration | Modules |
|-------|----------|---------|
| 2a: Setup | 1 day | config, logger, utils, scaffolding |
| 2b: Data Loading | 1-2 days | data_loader |
| 2c: Preprocessing | 2-3 days | preprocessor |
| 2d: Features | 2-3 days | feature_engineer |
| 2e: Models | 3-5 days | models |
| 2f: Tuning | 2-3 days | hyperparameter_tuner |
| 2g: Ensemble | 1-2 days | ensemble |
| 2h: Submission | 1 day | submission |
| 2i: Integration | 1 day | integration tests |
| **Total** | **~15 days** | All 9 modules + tests |

---

**Quickstart Status**: ✅ **READY FOR PHASE 2**

**Next Step**: Follow Phase 2a (Setup) from Section 2 above

---

**Document Version**: 1.0.0  
**Date**: 2025-11-13  
**Branch**: `001-ml-pipeline`
