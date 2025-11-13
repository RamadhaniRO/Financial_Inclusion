# Speckit Tasks: Phase 2 Implementation

**Generated**: 2025-11-13  
**Branch**: `001-ml-pipeline`  
**Duration**: ~15 days  
**Total Tasks**: 45 implementation tasks + 15 testing tasks = 60 total

---

## Overview

This task list follows the Phase 2 implementation roadmap from `quickstart.md` and is structured for the speckit.tasks command execution. Tasks are organized by sub-phase (2a-2i) with clear acceptance criteria.

---

## Phase 2a: Setup & Configuration (1 day)

### 2a.1: Create config.py Module
**File**: `src/financial_inclusion/config.py`  
**Priority**: P0 (blocking)  
**Dependencies**: None  
**Acceptance Criteria**:
- [ ] File created with RANDOM_STATE = 42
- [ ] Constants defined: DATA_PATHS, MODEL_PATHS, RANDOM_STATE, N_FOLDS, RANDOM_SEED_VALUE
- [ ] Type hints on all constants
- [ ] Docstring with module purpose
- [ ] Can be imported without errors

**Expected Output**: ~80 lines

---

### 2a.2: Create logger.py Module
**File**: `src/financial_inclusion/logger.py`  
**Priority**: P0 (blocking)  
**Dependencies**: config.py  
**Acceptance Criteria**:
- [ ] Logger configuration function: get_logger(name)
- [ ] Log to both console and file
- [ ] File location: `Files/logs/pipeline.log`
- [ ] Format includes timestamp, level, module name, message
- [ ] Test logger output manually

**Expected Output**: ~100 lines

---

### 2a.3: Create utils.py Module
**File**: `src/financial_inclusion/utils.py`  
**Priority**: P0 (blocking)  
**Dependencies**: logger.py, config.py  
**Acceptance Criteria**:
- [ ] Utility functions: ensure_directory(path), save_metadata(obj, path), load_metadata(path)
- [ ] Function for converting numpy types to JSON-serializable
- [ ] Error handling for file operations
- [ ] Type hints on all functions
- [ ] Docstrings with parameter types and return types

**Expected Output**: ~150 lines

---

### 2a.4: Create Directory Structure
**Directories**:
- [ ] `src/financial_inclusion/` (already exists)
- [ ] `tests/unit/`
- [ ] `tests/integration/`
- [ ] `tests/fixtures/`
- [ ] `Files/artifacts/`
- [ ] `Files/experiments/`
- [ ] `Files/logs/`
- [ ] `Files/submissions/`

**Acceptance Criteria**:
- [ ] All directories created
- [ ] `.gitkeep` files added to empty directories (optional but recommended)
- [ ] No git commits needed for empty directories yet

---

### 2a.5: Create conftest.py (Test Fixtures)
**File**: `tests/conftest.py`  
**Priority**: P1 (high)  
**Dependencies**: None  
**Acceptance Criteria**:
- [ ] Fixture: sample_train_data (100 rows, all features)
- [ ] Fixture: sample_test_data (30 rows, no target)
- [ ] Fixture: preprocessed_train_data (scaled, encoded)
- [ ] Fixture: trained_model_lr (Logistic Regression trained on sample)
- [ ] Fixtures return DataFrames with correct dtypes
- [ ] Fixtures use RANDOM_STATE=42

**Expected Output**: ~200 lines

---

### 2a.6: Commit Phase 2a
**Command**:
```powershell
git add src/financial_inclusion/config.py src/financial_inclusion/logger.py src/financial_inclusion/utils.py tests/conftest.py
git commit -m "feat(infrastructure): add config, logger, utils modules and test fixtures"
```

**Acceptance Criteria**:
- [ ] Commit message follows convention
- [ ] All 4 files committed
- [ ] No uncommitted changes remain

---

## Phase 2b: Data Loading & Validation (1-2 days)

### 2b.1: Create data_loader.py Module
**File**: `src/financial_inclusion/data_loader.py`  
**Priority**: P0 (blocking)  
**Dependencies**: config.py, logger.py, utils.py  
**Acceptance Criteria**:
- [ ] Function: load_training_data(path) -> DataFrame
- [ ] Function: load_test_data(path) -> DataFrame
- [ ] Function: validate_data(df, expected_shape, expected_columns) -> bool
- [ ] Training data: 33,610 rows, 14 columns (13 features + target)
- [ ] Test data: 10,087 rows, 13 columns (no target)
- [ ] Target column validated as binary (0/1)
- [ ] Logging of data shapes and dtypes
- [ ] Error handling for missing files
- [ ] Metadata dictionary created with load info

**Expected Output**: ~200 lines

---

### 2b.2: Create test_data_loader.py
**File**: `tests/unit/test_data_loader.py`  
**Priority**: P0 (blocking)  
**Dependencies**: data_loader.py, conftest.py  
**Acceptance Criteria**:
- [ ] Test: load_training_data() returns correct shape (33,610, 14)
- [ ] Test: load_test_data() returns correct shape (10,087, 13)
- [ ] Test: validate_data() passes for valid data
- [ ] Test: validate_data() fails for invalid shape
- [ ] Test: validate_data() fails for invalid columns
- [ ] Test: Missing file raises FileNotFoundError
- [ ] Test: Metadata contains expected keys
- [ ] Coverage: ≥85%

**Expected Output**: ~400 lines

**Run Tests**:
```powershell
pytest tests/unit/test_data_loader.py -v --cov=src/financial_inclusion/data_loader --cov-fail-under=85
```

---

### 2b.3: Commit Phase 2b
**Command**:
```powershell
git add src/financial_inclusion/data_loader.py tests/unit/test_data_loader.py
git commit -m "feat(data): implement data_loader module with CSV loading and validation

- Load training data (33,610 rows)
- Load test data (10,087 rows)
- Validate shape, columns, dtypes
- 85% test coverage"
```

---

## Phase 2c: Data Preprocessing (2-3 days)

### 2c.1: Create preprocessor.py Module
**File**: `src/financial_inclusion/preprocessor.py`  
**Priority**: P0 (blocking)  
**Dependencies**: config.py, logger.py, utils.py, data_loader.py  
**Acceptance Criteria**:
- [ ] Class: PreprocessedDataFrame (container for train/val/test)
- [ ] Function: fit_transform(train_data, test_data, n_splits=5, random_state=42)
- [ ] Impute missing numeric values (median by country/location_type)
- [ ] Impute missing categorical values (mode or target encoding)
- [ ] Scale numeric features (StandardScaler fit on train only)
- [ ] Create stratified CV folds (StratifiedKFold, n_splits=5)
- [ ] Return PreprocessedDataFrame with X_train, y_train, X_val, y_val, X_test, transformers, cv_indices
- [ ] No NaN values in output
- [ ] No leakage: scalers/encoders fit on train only

**Expected Output**: ~400 lines

---

### 2c.2: Create test_preprocessor.py
**File**: `tests/unit/test_preprocessor.py`  
**Priority**: P0 (blocking)  
**Dependencies**: preprocessor.py, conftest.py  
**Acceptance Criteria**:
- [ ] Test: fit_transform() returns PreprocessedDataFrame
- [ ] Test: No NaN values in outputs
- [ ] Test: Scaling applied (std ≈ 1.0 for train)
- [ ] Test: CV folds correct count (n_splits=5)
- [ ] Test: No leakage (scaler fit only on train)
- [ ] Test: Test data also scaled
- [ ] Test: Stratified folds have similar class proportions
- [ ] Test: Reproducibility (same seed → same CV indices)
- [ ] Coverage: ≥80%

**Expected Output**: ~500 lines

**Run Tests**:
```powershell
pytest tests/unit/test_preprocessor.py -v --cov=src/financial_inclusion/preprocessor --cov-fail-under=80
```

---

### 2c.3: Commit Phase 2c
**Command**:
```powershell
git add src/financial_inclusion/preprocessor.py tests/unit/test_preprocessor.py
git commit -m "feat(preprocessing): implement preprocessor with imputation, encoding, scaling

- Impute missing values (median/mode by domain)
- Scale numeric features (fit on train only)
- Create stratified CV folds (n=5)
- 80% test coverage"
```

---

## Phase 2d: Feature Engineering (2-3 days)

### 2d.1: Create feature_engineer.py Module
**File**: `src/financial_inclusion/feature_engineer.py`  
**Priority**: P0 (blocking)  
**Dependencies**: config.py, logger.py, utils.py, preprocessor.py  
**Acceptance Criteria**:
- [ ] Function: fit_engineer(preprocessed_data) -> Dict[features, registry]
- [ ] Domain-specific features created:
  - [ ] Age binning: [18-25], [26-40], [41-60], [60+]
  - [ ] Household dependency ratio: household_size / age
  - [ ] Digital inclusion score: cellphone + internet + mobile_money
  - [ ] Education level as ordinal: No formal=0 → Tertiary=4
  - [ ] Formal employment indicator
- [ ] Target encoding for high-cardinality features (>10):
  - [ ] job_type target encoding
  - [ ] country target encoding
- [ ] Feature registry CSV created with columns: original_name, engineered_name, transformation, cardinality
- [ ] Collinearity check (correlation <0.95)
- [ ] No NaN in engineered features

**Expected Output**: ~500 lines

---

### 2d.2: Create test_feature_engineer.py
**File**: `tests/unit/test_feature_engineer.py`  
**Priority**: P0 (blocking)  
**Dependencies**: feature_engineer.py, conftest.py  
**Acceptance Criteria**:
- [ ] Test: Age binning produces correct bins
- [ ] Test: Household ratio computed correctly
- [ ] Test: Digital score in range [0, 3]
- [ ] Test: Education level ordinal encoded
- [ ] Test: Target encoding preserves shape
- [ ] Test: No NaN in output features
- [ ] Test: Feature registry has all expected rows
- [ ] Test: No collinearity issues (correlation <0.95)
- [ ] Coverage: ≥75%

**Expected Output**: ~400 lines

**Run Tests**:
```powershell
pytest tests/unit/test_feature_engineer.py -v --cov=src/financial_inclusion/feature_engineer --cov-fail-under=75
```

---

### 2d.3: Commit Phase 2d
**Command**:
```powershell
git add src/financial_inclusion/feature_engineer.py tests/unit/test_feature_engineer.py
git commit -m "feat(features): implement feature engineering with domain-specific features

- Age binning (4 groups)
- Household dependency ratio
- Digital inclusion score
- Ordinal education encoding
- Target encoding for high-cardinality features
- Feature registry with transformation log
- 75% test coverage"
```

---

## Phase 2e: Model Training (3-5 days)

### 2e.1: Create models.py Module - Baseline Models
**File**: `src/financial_inclusion/models.py`  
**Priority**: P0 (blocking)  
**Dependencies**: config.py, logger.py, utils.py, preprocessor.py  
**Acceptance Criteria**:
- [ ] Function: train(preprocessed_data, model_type, hyperparameters) -> TrainedModel
- [ ] Baseline 1: Logistic Regression
  - [ ] target: 75-82% accuracy
  - [ ] Cross-validation with cv_scores
  - [ ] Class weights applied
  - [ ] Feature importance computed
- [ ] Baseline 2: Decision Tree
  - [ ] target: 78-84% accuracy
  - [ ] max_depth tuned for generalization
  - [ ] Feature importance computed
- [ ] Training on CV folds, validation metrics logged
- [ ] Reproducibility: RANDOM_STATE=42
- [ ] Metadata: hyperparameters, CV scores, git_commit, random_seed

**Expected Output**: ~400 lines

---

### 2e.2: Create models.py Module - Advanced Models
**Priority**: P0 (blocking)  
**Dependencies**: models.py (baseline), Phase 2e.1 complete  
**Acceptance Criteria**:
- [ ] Advanced 1: Random Forest
  - [ ] target: 82-88% accuracy
  - [ ] n_estimators tuned
  - [ ] Feature importance from tree ensemble
- [ ] Advanced 2: XGBoost
  - [ ] target: 85-92% accuracy (before tuning)
  - [ ] scale_pos_weight for class imbalance
  - [ ] Feature importance SHAP-compatible
- [ ] Advanced 3: LightGBM
  - [ ] target: 85-92% accuracy (before tuning)
  - [ ] is_unbalance=True for class balance
  - [ ] Feature importance computed
- [ ] All models use random_state=RANDOM_STATE
- [ ] All return TrainedModel object with metadata

**Expected Output**: ~400 lines (addition to models.py)

---

### 2e.3: Create test_models.py
**File**: `tests/unit/test_models.py`  
**Priority**: P0 (blocking)  
**Dependencies**: models.py, conftest.py  
**Acceptance Criteria**:
- [ ] Test: Each model trains without error
- [ ] Test: Predictions shape matches test size
- [ ] Test: Predictions in valid range (for probability: [0.0, 1.0])
- [ ] Test: CV scores in range [0.0, 1.0]
- [ ] Test: Feature importance computed for all models
- [ ] Test: Metadata contains required keys (hyperparameters, cv_scores, random_seed)
- [ ] Test: Reproducibility (same seed → same scores)
- [ ] Test: Each model meets baseline accuracy target
- [ ] Coverage: ≥80%

**Expected Output**: ~500 lines

**Run Tests**:
```powershell
pytest tests/unit/test_models.py -v --cov=src/financial_inclusion/models --cov-fail-under=80
```

---

### 2e.4: Commit Phase 2e
**Command**:
```powershell
git add src/financial_inclusion/models.py tests/unit/test_models.py
git commit -m "feat(models): implement baseline and advanced model training with CV

- Baseline: Logistic Regression (75-82%)
- Baseline: Decision Tree (78-84%)
- Advanced: Random Forest (82-88%)
- Advanced: XGBoost (85-92%)
- Advanced: LightGBM (85-92%)
- Cross-validation with stratified folds
- Feature importance for all models
- 80% test coverage"
```

---

## Phase 2f: Hyperparameter Tuning (2-3 days)

### 2f.1: Create hyperparameter_tuner.py Module
**File**: `src/financial_inclusion/hyperparameter_tuner.py`  
**Priority**: P1 (high)  
**Dependencies**: config.py, logger.py, utils.py, models.py  
**Acceptance Criteria**:
- [ ] Function: tune(preprocessed_data, model_type, n_trials) -> TrainedModel
- [ ] Optuna optimization with TPESampler(seed=RANDOM_STATE)
- [ ] Objective function: CV mean AUC-ROC
- [ ] Search spaces per model:
  - [ ] XGBoost: max_depth, learning_rate, subsample, colsample_bytree
  - [ ] LightGBM: num_leaves, learning_rate, subsample, colsample_bytree
- [ ] Function: log_experiment(model_name, hyperparameters, cv_scores, commit_hash)
- [ ] Experiment log CSV created at `Files/experiments/experiment_log.csv`
- [ ] Log columns: experiment_id, model_name, hyperparameters (JSON), cv_mean, cv_std, cv_scores (JSON), accuracy_mean, f1_mean, timestamp, git_commit, random_seed

**Expected Output**: ~400 lines

---

### 2f.2: Create test_hyperparameter_tuner.py
**File**: `tests/unit/test_hyperparameter_tuner.py`  
**Priority**: P1 (high)  
**Dependencies**: hyperparameter_tuner.py, conftest.py  
**Acceptance Criteria**:
- [ ] Test: tune() returns TrainedModel
- [ ] Test: Tuned model has better CV scores than baseline
- [ ] Test: Experiment logging works
- [ ] Test: Experiment CSV file created
- [ ] Test: CSV has correct columns and format
- [ ] Test: Metadata preserved (random_seed=42)
- [ ] Coverage: ≥70%

**Expected Output**: ~300 lines

**Run Tests**:
```powershell
pytest tests/unit/test_hyperparameter_tuner.py -v --cov=src/financial_inclusion/hyperparameter_tuner --cov-fail-under=70
```

---

### 2f.3: Commit Phase 2f
**Command**:
```powershell
git add src/financial_inclusion/hyperparameter_tuner.py tests/unit/test_hyperparameter_tuner.py
git commit -m "feat(tuning): implement hyperparameter optimization with Optuna and experiment tracking

- Optuna TPESampler with seed=42
- XGBoost hyperparameter search space
- LightGBM hyperparameter search space
- Experiment tracking CSV logging
- 70% test coverage"
```

---

## Phase 2g: Ensemble Building (1-2 days)

### 2g.1: Create ensemble.py Module
**File**: `src/financial_inclusion/ensemble.py`  
**Priority**: P1 (high)  
**Dependencies**: config.py, logger.py, utils.py, models.py  
**Acceptance Criteria**:
- [ ] Function: combine(base_models, strategy='voting', weights=None) -> EnsembleModel
- [ ] Strategy: Weighted voting (weighted average of predictions)
- [ ] Auto-weight function: _auto_weight_models(base_models, val_scores)
  - [ ] Inverse variance weighting
  - [ ] Weights sum to 1.0
- [ ] Constraint validation: Ensemble AUC > max(base_model_AUC)
- [ ] Base models: XGBoost best, LightGBM best, Random Forest backup
- [ ] Predictions in range [0.0, 1.0]
- [ ] Metadata: base_models, ensemble_weights, voting_strategy, cv_scores

**Expected Output**: ~300 lines

---

### 2g.2: Create test_ensemble.py
**File**: `tests/unit/test_ensemble.py`  
**Priority**: P1 (high)  
**Dependencies**: ensemble.py, conftest.py  
**Acceptance Criteria**:
- [ ] Test: combine() returns EnsembleModel
- [ ] Test: Weights sum to 1.0
- [ ] Test: Ensemble predictions in [0.0, 1.0]
- [ ] Test: Ensemble performance exceeds base models
- [ ] Test: Metadata contains base_models and weights
- [ ] Coverage: ≥75%

**Expected Output**: ~300 lines

**Run Tests**:
```powershell
pytest tests/unit/test_ensemble.py -v --cov=src/financial_inclusion/ensemble --cov-fail-under=75
```

---

### 2g.3: Commit Phase 2g
**Command**:
```powershell
git add src/financial_inclusion/ensemble.py tests/unit/test_ensemble.py
git commit -m "feat(ensemble): implement ensemble combining via weighted averaging

- Weighted voting (inverse variance weighting)
- Base models: XGBoost, LightGBM, Random Forest
- Ensemble constraint: performance > all base models
- 75% test coverage"
```

---

## Phase 2h: Submission Generation (1 day)

### 2h.1: Create submission.py Module
**File**: `src/financial_inclusion/submission.py`  
**Priority**: P0 (critical)  
**Dependencies**: config.py, logger.py, utils.py, models.py, ensemble.py  
**Acceptance Criteria**:
- [ ] Function: generate(ensemble_model, test_data) -> SubmissionFile
- [ ] Format validation:
  - [ ] Columns: unique_id, bank_account
  - [ ] Rows: 10,087
  - [ ] Predictions in [0.0, 1.0]
  - [ ] No NaN values
  - [ ] unique_id order matches test set
- [ ] Function: _format_submission(unique_id, predictions) -> DataFrame
- [ ] Function: _validate_submission(submission_df, test_unique_id) -> bool
- [ ] Function: _save_submission(submission_df, model_name, commit_hash) -> str
  - [ ] Save to `Files/submissions/submission_{timestamp}_{model_name}.csv`
  - [ ] Save metadata JSON alongside CSV
- [ ] Metadata JSON includes: model_name, timestamp, git_commit, random_seed, cv_scores, ensemble_weights, notes

**Expected Output**: ~350 lines

---

### 2h.2: Create test_submission.py
**File**: `tests/unit/test_submission.py`  
**Priority**: P0 (critical)  
**Dependencies**: submission.py, conftest.py  
**Acceptance Criteria**:
- [ ] Test: generate() returns valid SubmissionFile
- [ ] Test: Format validation passes (columns, rows, dtypes)
- [ ] Test: unique_id alignment with test set
- [ ] Test: Predictions in valid range
- [ ] Test: No missing values
- [ ] Test: File save/load works
- [ ] Test: Metadata JSON created and parseable
- [ ] Coverage: ≥90%

**Expected Output**: ~400 lines

**Run Tests**:
```powershell
pytest tests/unit/test_submission.py -v --cov=src/financial_inclusion/submission --cov-fail-under=90
```

---

### 2h.3: Commit Phase 2h
**Command**:
```powershell
git add src/financial_inclusion/submission.py tests/unit/test_submission.py
git commit -m "feat(submission): implement submission generation with validation and metadata

- Format validation (10,087 rows, 2 columns)
- Predictions in [0.0, 1.0] range
- Metadata JSON with model info
- 90% test coverage (critical module)"
```

---

## Phase 2i: End-to-End Integration Test (1 day)

### 2i.1: Create test_pipeline_e2e.py
**File**: `tests/integration/test_pipeline_e2e.py`  
**Priority**: P1 (high)  
**Dependencies**: All modules (2a-2h complete)  
**Acceptance Criteria**:
- [ ] Test: load_training_data() and load_test_data() work
- [ ] Test: Preprocessing completes without error
- [ ] Test: Feature engineering produces engineered features
- [ ] Test: Baseline model (Logistic Regression) trains
- [ ] Test: Advanced model (XGBoost) trains
- [ ] Test: Ensemble created from base models
- [ ] Test: Submission generated and validated
- [ ] Test: Complete pipeline runs in <30 seconds (on sample data)
- [ ] Test: Reproducibility (rerun with same seed → identical predictions)
- [ ] Coverage: Integration test passing

**Expected Output**: ~400 lines

**Run Tests**:
```powershell
pytest tests/integration/test_pipeline_e2e.py -v
```

---

### 2i.2: Commit Phase 2i
**Command**:
```powershell
git add tests/integration/test_pipeline_e2e.py
git commit -m "test(integration): add end-to-end pipeline test

- Load data
- Preprocess
- Engineer features
- Train baseline and advanced models
- Create ensemble
- Generate submission
- Verify reproducibility"
```

---

## Quality Assurance & Final Steps

### QA.1: Code Quality Check (All Modules)
**Command**:
```powershell
# Format all code
black src/ tests/

# Lint all code
flake8 src/ tests/ --max-line-length=100

# Run all tests with coverage
pytest tests/ --cov=src/financial_inclusion --cov-fail-under=70 -v
```

**Acceptance Criteria**:
- [ ] black: No changes needed (code already formatted)
- [ ] flake8: 0 violations
- [ ] pytest: All tests pass
- [ ] Coverage: ≥70% overall, module-specific targets met

---

### QA.2: Documentation & Comments
**Tasks**:
- [ ] Review all function docstrings (parameter types, return types, examples)
- [ ] Add inline comments for complex logic
- [ ] Update `src/financial_inclusion/__init__.py` with exports
- [ ] Create `IMPLEMENTATION_NOTES.md` with decisions and trade-offs

---

### QA.3: Final Integration Test
**Command**:
```powershell
pytest tests/integration/test_pipeline_e2e.py -v --tb=short
```

**Acceptance Criteria**:
- [ ] End-to-end test passes
- [ ] Pipeline completes without error
- [ ] Output files exist: submission CSV, metadata JSON, experiment log

---

### FINAL.1: Git Final Commit
**Command**:
```powershell
git add -A
git commit -m "docs: add implementation notes and finalize Phase 2

Phase 2 implementation complete:
- 9 source modules implemented
- 7 test modules with >70% coverage
- End-to-end integration test passing
- Experiment tracking CSV populated
- Submission file generated and validated
- Ready for Phase 3 model training and tuning"
```

**Acceptance Criteria**:
- [ ] All changes committed
- [ ] No uncommitted changes
- [ ] Git log shows clean history

---

## Summary by Phase

| Phase | Duration | Tasks | Commits | Key Output |
|-------|----------|-------|---------|-----------|
| 2a | 1 day | 6 tasks | 1 commit | Infrastructure (config, logger, utils) |
| 2b | 1-2 days | 3 tasks | 1 commit | data_loader.py + tests |
| 2c | 2-3 days | 3 tasks | 1 commit | preprocessor.py + tests |
| 2d | 2-3 days | 3 tasks | 1 commit | feature_engineer.py + tests |
| 2e | 3-5 days | 4 tasks | 1 commit | models.py + tests (5 models) |
| 2f | 2-3 days | 3 tasks | 1 commit | hyperparameter_tuner.py + experiment tracking |
| 2g | 1-2 days | 3 tasks | 1 commit | ensemble.py + tests |
| 2h | 1 day | 3 tasks | 1 commit | submission.py + tests |
| 2i | 1 day | 2 tasks | 1 commit | end-to-end integration test |
| QA | 1 day | 3 tasks | 1 commit | Code quality + documentation |
| **Total** | **~15 days** | **42 tasks** | **10 commits** | **Complete Phase 2** |

---

## Task Execution Commands

### All Tasks (Sequential Execution)
```powershell
# Phase 2a: Setup
# (Create files manually following 2a.1-2a.5, then commit 2a.6)

# Phase 2b: Data Loading
# (Create 2b.1-2b.2, then commit 2b.3)

# Phase 2c: Preprocessing
# (Create 2c.1-2c.2, then commit 2c.3)

# ... (continue for 2d-2i)

# Final Quality Assurance
black src/ tests/
flake8 src/ tests/ --max-line-length=100
pytest tests/ --cov=src/financial_inclusion --cov-fail-under=70 -v
```

### Run All Tests
```powershell
pytest tests/ -v --cov=src/financial_inclusion --cov-fail-under=70
```

### Generate Coverage Report
```powershell
pytest tests/ --cov=src/financial_inclusion --cov-report=html
```

---

## Success Metrics

**Completion Criteria**:
- ✅ 42 implementation tasks completed
- ✅ 9 source modules created
- ✅ 7 unit test modules created
- ✅ 1 integration test module created
- ✅ >70% overall test coverage
- ✅ End-to-end pipeline passing
- ✅ Experiment tracking CSV populated
- ✅ Final submission file generated
- ✅ All code passes linting (black, flake8)
- ✅ Git history clean with 10 meaningful commits

**Estimated Timeline**: 15 calendar days (assuming 6 hours/day development)

---

## Notes for Execution

1. **Dependencies**: Run `pip install -r requirements.txt` before starting (especially `category_encoders`, `optuna`, `lightgbm`)
2. **Random Seed**: Always use `random_state=RANDOM_STATE` (value: 42) in all stochastic operations
3. **Data Leakage**: Never fit scalers/encoders on test data; fit on train only
4. **Testing**: Run pytest after each phase to catch errors early
5. **Git Commits**: Commit after each phase (or after each major component) to maintain history
6. **Documentation**: Add docstrings as you code, don't leave for later
7. **Code Quality**: Run black and flake8 before committing

---

**Task List Version**: 1.0.0  
**Generated**: 2025-11-13  
**Branch**: `001-ml-pipeline`  
**Status**: Ready for execution via `speckit tasks`
