# Phase 1: Data Model & System Design

**Date**: 2025-11-13  
**Branch**: `001-ml-pipeline`  
**Prerequisite**: `research.md` (Phase 0 complete)  
**Objective**: Define data entities, validation rules, relationships, and API contracts

---

## Executive Summary

Phase 1 translates research findings from Phase 0 into concrete data model and API contracts. This document specifies:

1. **Data Entities** — Core objects in the system (TrainingDataFrame, ProcessedDataFrame, TrainedModel, SubmissionFile)
2. **Validation Rules** — Constraints enforced at each stage
3. **Relationships** — How entities connect and transform
4. **State Transitions** — Object lifecycle (raw → preprocessed → trained → submitted)
5. **API Contracts** — Function signatures and interfaces for each module

---

## 1. Core Data Entities

### 1.1 Entity: TrainingDataFrame

**Purpose**: Represents raw training data loaded from `Train.csv`

**Fields**:
```python
class TrainingDataFrame:
    X_train: pd.DataFrame          # Input features (13 columns, 33,610 rows)
    y_train: pd.Series             # Target variable (33,610 values, binary 0/1)
    feature_names: List[str]       # Column names (immutable)
    row_count: int                 # 33,610
    column_count: int              # 13
    missing_value_stats: Dict      # Per-feature missing %
    metadata: Dict                 # Creation timestamp, source file path
```

**Fields Detail**:

| Field | Type | Description | Validation |
|-------|------|-------------|-----------|
| `X_train` | DataFrame | All 13 feature columns | Shape (33610, 13), no NaN in numeric cols |
| `y_train` | Series | Binary target (0/1) | Length 33610, values in {0, 1} only |
| `feature_names` | List[str] | Feature column order | Length 13, matches Train.csv header |
| `row_count` | int | Number of training samples | Equals 33,610 |
| `column_count` | int | Number of features | Equals 13 |
| `missing_value_stats` | Dict | % missing per feature | Per-feature coverage % |
| `metadata` | Dict | Source and timing info | {'source': 'Files/Data/Train.csv', 'timestamp': '2025-11-13T...', 'shape': (33610, 13)} |

**Validation Rules**:
```python
assert X_train.shape == (33610, 13), "Training data must have 33,610 rows and 13 features"
assert y_train.shape == (33610,), "Target must have 33,610 labels"
assert set(y_train.unique()) == {0, 1}, "Target must be binary (0/1)"
assert X_train.index.is_unique, "No duplicate rows allowed"
assert feature_names == X_train.columns.tolist(), "Feature names must match DataFrame columns"
```

**State Transitions**:
- **Created From**: `data_loader.load_training_data()` → Returns TrainingDataFrame
- **Consumed By**: `preprocessor.fit()` → Begins preprocessing workflow
- **Lifecycle**: Raw Data → (in-memory) → Preprocessing

**Relationships**:
- 1:1 with `TestDataFrame` (parallel data pipeline)
- Contains input for `PreprocessedDataFrame` creation

---

### 1.2 Entity: TestDataFrame

**Purpose**: Represents raw test data loaded from `Test.csv`

**Fields**:
```python
class TestDataFrame:
    X_test: pd.DataFrame           # Input features (13 columns, 10,087 rows)
    feature_names: List[str]       # Column names (immutable)
    unique_id: pd.Series           # Index (format: "uniqueid_{N} x {Country}")
    row_count: int                 # 10,087
    column_count: int              # 13
    metadata: Dict                 # Creation timestamp, source file path
```

**Validation Rules**:
```python
assert X_test.shape == (10087, 13), "Test data must have 10,087 rows and 13 features"
assert feature_names == X_test.columns.tolist(), "Feature names must match TrainingDataFrame"
assert unique_id.shape == (10087,), "Must have 10,087 unique identifiers"
assert unique_id.str.contains(" x ").all(), "unique_id format must be 'uniqueid_N x Country'"
assert not unique_id.duplicated().any(), "unique_id values must be unique"
```

**State Transitions**:
- **Created From**: `data_loader.load_test_data()` → Returns TestDataFrame
- **Consumed By**: `preprocessor.transform()` → Applies training preprocessing to test
- **Lifecycle**: Raw Data → (in-memory) → Preprocessing

---

### 1.3 Entity: PreprocessedDataFrame

**Purpose**: Represents cleaned, normalized, and encoded data ready for modeling

**Fields**:
```python
class PreprocessedDataFrame:
    X_train: pd.DataFrame          # Preprocessed training features
    y_train: pd.Series             # Target variable (unchanged)
    X_val: pd.DataFrame            # Validation features (stratified split)
    y_val: pd.Series               # Validation target
    X_test: pd.DataFrame           # Preprocessed test features
    feature_names: List[str]       # Transformed feature names
    transformers: Dict             # Fitted scalers, encoders for reproducibility
    cv_fold_indices: List[Tuple]   # Stratified K-Fold indices
    metadata: Dict                 # Preprocessing decisions, missing imputation stats
    feature_registry: pd.DataFrame # Original -> Engineered feature mapping
```

**Fields Detail**:

| Field | Type | Description | Validation |
|-------|------|-------------|-----------|
| `X_train` | DataFrame | No NaNs, scaled numerics, encoded categoricals | Shape (train_size, N_features), no NaNs |
| `y_train` | Series | Target (unchanged from TrainingDataFrame) | Length train_size, values {0, 1} |
| `X_val` | DataFrame | Validation subset from stratified split | Shape (val_size, N_features), no NaNs |
| `y_val` | Series | Validation target | Length val_size, stratified distribution |
| `X_test` | DataFrame | Test features with same transformations as train | Shape (10087, N_features), no NaNs |
| `feature_names` | List[str] | Transformed feature column names | Length equals N_features |
| `transformers` | Dict | Fitted scalers (StandardScaler), encoders (TargetEncoder) | Keys: feature names, values: fitted objects |
| `cv_fold_indices` | List | Stratified K-Fold indices for reproducibility | List of (train_idx, test_idx) tuples, k=5 |
| `metadata` | Dict | Imputation strategy, missing %, scaling parameters | {'imputation': {...}, 'scaling': {...}, 'timestamp': ...} |
| `feature_registry` | DataFrame | Original → engineered mapping + data types | Columns: original_name, engineered_name, transformation, data_type |

**Validation Rules**:
```python
# Shape validation
assert X_train.shape[1] == len(feature_names), "Feature count must match"
assert len(X_train) == len(y_train), "Train features and target must have same row count"
assert X_val.shape[1] == X_train.shape[1], "Val features must match train feature count"
assert X_test.shape[1] == X_train.shape[1], "Test features must match train feature count"

# Data integrity
assert X_train.isna().sum().sum() == 0, "No NaN allowed in train features"
assert X_val.isna().sum().sum() == 0, "No NaN allowed in val features"
assert X_test.isna().sum().sum() == 0, "No NaN allowed in test features"

# Numeric scaling validation
assert X_train[numeric_features].min().min() >= -5, "Scaled numerics in valid range"
assert X_train[numeric_features].max().max() <= 5, "Scaled numerics in valid range"

# CV folds validation
assert len(cv_fold_indices) == 5, "Must have 5 folds"
for train_idx, test_idx in cv_fold_indices:
    assert len(set(train_idx) & set(test_idx)) == 0, "Train and test indices must not overlap"

# Feature registry validation
assert len(feature_registry) == len(feature_names), "Registry must cover all features"
```

**State Transitions**:
- **Created From**: `preprocessor.fit_transform(TrainingDataFrame, TestDataFrame)` → Returns PreprocessedDataFrame
- **Consumed By**: `models.train()`, `feature_engineer.fit()` → Uses for modeling
- **Lifecycle**: TrainingDataFrame → Preprocessing → PreprocessedDataFrame → Modeling

**Relationships**:
- 1:1 with TrainingDataFrame (derived from it)
- 1:1 with TestDataFrame (synchronized transformations)
- Contains encoders/scalers for reproducibility
- Enables multiple model training on same preprocessing

---

### 1.4 Entity: TrainedModel

**Purpose**: Represents a fitted ML model with metadata for reproducibility and evaluation

**Fields**:
```python
class TrainedModel:
    model_object: Union[LR, RF, XGB, LGBM]  # Fitted scikit-learn compatible model
    model_name: str                 # Name (e.g., "xgboost_v1", "ensemble_voting")
    hyperparameters: Dict           # Model hyperparameters used
    cv_scores: np.ndarray           # Cross-validation scores (AUC-ROC per fold)
    cv_mean: float                  # Mean CV score
    cv_std: float                   # Std dev of CV scores
    train_score: float              # Train set performance (AUC-ROC)
    val_score: float                # Validation set performance (AUC-ROC)
    test_predictions: np.ndarray    # Predictions on test set [0.0, 1.0]
    feature_importance: pd.DataFrame # Feature importance scores
    metadata: Dict                  # Timestamp, git commit, seed, training time
```

**Fields Detail**:

| Field | Type | Description | Validation |
|-------|------|-------------|-----------|
| `model_object` | Model | Fitted ML model (pickle-able) | Not None, has predict() method |
| `model_name` | str | Unique model identifier | Non-empty, no spaces |
| `hyperparameters` | Dict | All tuned parameters | JSON-serializable |
| `cv_scores` | np.ndarray | Score per CV fold | Length 5 (for k=5), values [0.0, 1.0] |
| `cv_mean` | float | Mean of cv_scores | Equals np.mean(cv_scores) |
| `cv_std` | float | Std of cv_scores | Equals np.std(cv_scores) |
| `train_score` | float | Train AUC-ROC | [0.0, 1.0] |
| `val_score` | float | Validation AUC-ROC | [0.0, 1.0] |
| `test_predictions` | np.ndarray | Predictions [0.0, 1.0] | Length 10,087 |
| `feature_importance` | DataFrame | Feature name + importance score | Columns: [feature, importance], sorted descending |
| `metadata` | Dict | Reproducibility info | {'timestamp': ISO, 'git_commit': 'abc123...', 'random_seed': 42, 'training_time_sec': 45.2} |

**Validation Rules**:
```python
assert model_object is not None, "Model must be fitted"
assert hasattr(model_object, 'predict'), "Model must have predict() method"
assert len(cv_scores) == 5, "Must have 5 CV scores"
assert all(0.0 <= s <= 1.0 for s in cv_scores), "CV scores must be probabilities"
assert abs(cv_mean - np.mean(cv_scores)) < 1e-6, "cv_mean must equal mean of cv_scores"
assert len(test_predictions) == 10087, "Test predictions must have 10,087 values"
assert all(0.0 <= p <= 1.0 for p in test_predictions), "Predictions must be probabilities"
assert feature_importance.shape[0] > 0, "Feature importance must be populated"
assert metadata.get('git_commit') is not None, "git_commit must be in metadata"
assert metadata.get('random_seed') == 42, "random_seed must be 42"
```

**State Transitions**:
- **Created From**: `models.train(PreprocessedDataFrame)` → Returns TrainedModel
- **Consumed By**: `ensemble.combine()`, `submission.generate()` → Uses for predictions
- **Persisted To**: `Files/artifacts/{model_name}.pkl` + metadata JSON
- **Lifecycle**: PreprocessedDataFrame → Training → TrainedModel → Evaluation → Ensemble/Submission

**Relationships**:
- Many:1 to Ensemble (multiple models combined into one)
- 1:1 with experiment log entry (row in experiment_log.csv)

---

### 1.5 Entity: EnsembleModel

**Purpose**: Represents a combined model using voting or stacking of base learners

**Fields**:
```python
class EnsembleModel(TrainedModel):  # Inherits from TrainedModel
    base_models: List[TrainedModel] # Individual models to combine
    ensemble_weights: Dict          # Model name → weight mapping
    voting_strategy: str            # "voting" or "stacking"
    meta_learner: Optional[Model]   # For stacking: meta-learner model
    base_predictions_train: np.ndarray  # Meta-features for stacking
```

**Additional Fields**:

| Field | Type | Description | Validation |
|-------|------|-------------|-----------|
| `base_models` | List | Trained base models to ensemble | Length >= 2, all TrainedModel instances |
| `ensemble_weights` | Dict | Weight per base model | Keys: model_name, values: sum to 1.0 |
| `voting_strategy` | str | "averaging", "voting", or "stacking" | One of allowed values |
| `meta_learner` | Model | Stacking meta-learner (if used) | None if voting, fitted model if stacking |
| `base_predictions_train` | np.ndarray | Meta-features for stacking | Shape (train_size, n_base_models) |

**Validation Rules**:
```python
assert len(base_models) >= 2, "Ensemble must have at least 2 base models"
assert abs(sum(ensemble_weights.values()) - 1.0) < 1e-6, "Weights must sum to 1.0"
assert all(w > 0 for w in ensemble_weights.values()), "All weights must be positive"
assert voting_strategy in ["averaging", "voting", "stacking"], "Invalid voting strategy"
if voting_strategy == "stacking":
    assert meta_learner is not None, "Stacking requires meta_learner"
    assert base_predictions_train.shape[1] == len(base_models), "Meta-features must match base model count"
# Ensemble must perform better than all base models
assert val_score > max(m.val_score for m in base_models), "Ensemble must exceed best base model"
```

**Relationships**:
- Composite pattern: Contains multiple TrainedModel objects
- 1:1 with Submission (generates final predictions)

---

### 1.6 Entity: SubmissionFile

**Purpose**: Represents the final submission CSV ready for competition upload

**Fields**:
```python
class SubmissionFile:
    unique_id: pd.Series           # Test identifiers (10,087 values)
    predictions: pd.Series         # Bank account predictions (10,087 values, [0.0, 1.0])
    submission_df: pd.DataFrame    # Final CSV (columns: unique_id, bank_account)
    format_valid: bool             # Validation status
    validation_errors: List[str]   # Errors found (if any)
    metadata: Dict                 # Model used, timestamp, git commit
```

**Fields Detail**:

| Field | Type | Description | Validation |
|-------|------|-------------|-----------|
| `unique_id` | Series | Test identifiers | Length 10,087, format "uniqueid_N x Country" |
| `predictions` | Series | Predicted probabilities [0.0, 1.0] | Length 10,087, all in [0.0, 1.0] |
| `submission_df` | DataFrame | Final CSV (2 columns) | Columns: ['unique_id', 'bank_account'], 10,087 rows |
| `format_valid` | bool | Validation result | True if all checks pass |
| `validation_errors` | List | Error messages | Empty if valid, else list of issues |
| `metadata` | Dict | Model and reproducibility info | {'model_name': ..., 'timestamp': ..., 'git_commit': ..., 'auc_score': 0.95} |

**Validation Rules**:
```python
# Column names and count
assert list(submission_df.columns) == ['unique_id', 'bank_account'], "Column names must match sample"
assert submission_df.shape == (10087, 2), "Must have 10,087 rows and 2 columns"

# Data integrity
assert submission_df['unique_id'].is_unique, "All unique_id must be unique"
assert not submission_df['unique_id'].isna().any(), "No missing unique_id allowed"
assert not submission_df['bank_account'].isna().any(), "No missing predictions allowed"

# Prediction ranges
assert submission_df['bank_account'].min() >= 0.0, "Predictions must be >= 0.0"
assert submission_df['bank_account'].max() <= 1.0, "Predictions must be <= 1.0"

# Alignment with test set
assert all(submission_df['unique_id'] == test_unique_id), "unique_id must match test set order"

# Metadata
assert metadata.get('git_commit') is not None, "Must have git commit hash"
assert metadata.get('model_name') is not None, "Must have model name"
```

**State Transitions**:
- **Created From**: `submission.generate(EnsembleModel, TestDataFrame)` → Returns SubmissionFile
- **Persisted To**: `Files/submissions/submission_{datetime}_{commit}.csv`
- **Lifecycle**: EnsembleModel + TestDataFrame → Submission generation → SubmissionFile → Upload to competition

---

## 2. Data Pipeline Workflow

### 2.1 Transformation Pipeline Diagram

```
TrainingDataFrame + TestDataFrame
         ↓
   data_loader.load()
         ↓
 PreprocessedDataFrame
    ↙          ↘
models.train()  feature_engineer.fit()
    ↓                  ↓
TrainedModel[]    feature_registry
    ↓
ensemble.combine()
    ↓
EnsembleModel
    ↓
submission.generate()
    ↓
SubmissionFile
```

### 2.2 State Transitions & Invariants

**Invariant 1: Data Leakage Prevention**
- All scalers/encoders MUST be fitted on TrainingDataFrame ONLY
- Same fitted objects MUST be applied to TestDataFrame and validation sets
- Test set statistics must NEVER influence training preprocessing

**Invariant 2: Reproducibility**
- RANDOM_STATE=42 MUST be set in all stochastic operations
- CV fold indices MUST be persisted for exact reproduction
- Model artifacts MUST include git commit hash and random seed

**Invariant 3: Stratification**
- CV splits MUST be stratified by target variable
- For geographic balance, splits SHOULD be multi-level stratified (target × country)
- All folds MUST have similar class distribution

---

## 3. API Contracts

### 3.1 Module: data_loader

**Purpose**: Load and validate raw data from CSV files

**Function: `load_training_data(path: str) -> TrainingDataFrame`**
```python
def load_training_data(path: str = "Files/Data/Train.csv") -> TrainingDataFrame:
    """
    Load training data from CSV and validate.
    
    Args:
        path: Path to Train.csv
        
    Returns:
        TrainingDataFrame with 33,610 samples and 13 features
        
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If shape or data type validation fails
    """
```

**Function: `load_test_data(path: str) -> TestDataFrame`**
```python
def load_test_data(path: str = "Files/Data/Test.csv") -> TestDataFrame:
    """
    Load test data from CSV and validate.
    
    Args:
        path: Path to Test.csv
        
    Returns:
        TestDataFrame with 10,087 samples and 13 features
        
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If shape or data type validation fails
    """
```

---

### 3.2 Module: preprocessor

**Purpose**: Clean, normalize, and encode data for modeling

**Function: `fit_transform(train_data: TrainingDataFrame, test_data: TestDataFrame) -> PreprocessedDataFrame`**
```python
def fit_transform(
    train_data: TrainingDataFrame,
    test_data: TestDataFrame,
    n_splits: int = 5,
    random_state: int = 42
) -> PreprocessedDataFrame:
    """
    Fit preprocessing on training data and transform both train and test.
    
    Args:
        train_data: TrainingDataFrame
        test_data: TestDataFrame
        n_splits: Number of CV folds (default 5)
        random_state: Seed for reproducibility
        
    Returns:
        PreprocessedDataFrame with stratified splits
        
    Raises:
        ValueError: If validation fails
    """
```

---

### 3.3 Module: feature_engineer

**Purpose**: Create domain-specific features and maintain registry

**Function: `fit_engineer(preprocessed_data: PreprocessedDataFrame) -> Dict`**
```python
def fit_engineer(
    preprocessed_data: PreprocessedDataFrame
) -> Dict:
    """
    Fit feature engineering transformations.
    
    Returns:
        Dict with keys:
        - 'X_train': Engineered train features
        - 'X_val': Engineered val features
        - 'X_test': Engineered test features
        - 'feature_registry': Mapping of original → engineered features
        - 'feature_importance': Initial importance scores
    """
```

---

### 3.4 Module: models

**Purpose**: Train individual ML models with cross-validation

**Function: `train(preprocessed_data: PreprocessedDataFrame, model_type: str) -> TrainedModel`**
```python
def train(
    preprocessed_data: PreprocessedDataFrame,
    model_type: str = "xgboost",
    hyperparameters: Dict = None
) -> TrainedModel:
    """
    Train a single model with stratified CV.
    
    Args:
        preprocessed_data: PreprocessedDataFrame
        model_type: One of ["lr", "rf", "xgboost", "lightgbm"]
        hyperparameters: Model-specific hyperparams (uses defaults if None)
        
    Returns:
        TrainedModel with CV scores and test predictions
        
    Raises:
        ValueError: If model_type invalid or training fails
    """
```

---

### 3.5 Module: hyperparameter_tuner

**Purpose**: Optimize hyperparameters using Optuna

**Function: `tune(preprocessed_data: PreprocessedDataFrame, model_type: str, n_trials: int = 50) -> TrainedModel`**
```python
def tune(
    preprocessed_data: PreprocessedDataFrame,
    model_type: str = "xgboost",
    n_trials: int = 50
) -> TrainedModel:
    """
    Hyperparameter optimization using Optuna.
    
    Args:
        preprocessed_data: PreprocessedDataFrame
        model_type: Model to optimize
        n_trials: Number of Optuna trials
        
    Returns:
        TrainedModel with best hyperparameters found
        
    Side Effects:
        Logs experiment to experiment_log.csv
    """
```

---

### 3.6 Module: ensemble

**Purpose**: Combine multiple models via voting or stacking

**Function: `combine(base_models: List[TrainedModel], strategy: str = "voting") -> EnsembleModel`**
```python
def combine(
    base_models: List[TrainedModel],
    strategy: str = "voting",
    weights: Dict = None
) -> EnsembleModel:
    """
    Combine base models into ensemble.
    
    Args:
        base_models: List of at least 2 TrainedModel objects
        strategy: "averaging", "voting", or "stacking"
        weights: Model name → weight mapping (auto-computed if None)
        
    Returns:
        EnsembleModel with combined predictions
        
    Raises:
        ValueError: If < 2 models or ensemble performance insufficient
    """
```

---

### 3.7 Module: submission

**Purpose**: Generate competition submission file

**Function: `generate(ensemble_model: EnsembleModel, test_data: TestDataFrame) -> SubmissionFile`**
```python
def generate(
    ensemble_model: EnsembleModel,
    test_data: TestDataFrame
) -> SubmissionFile:
    """
    Generate submission CSV from ensemble predictions.
    
    Args:
        ensemble_model: EnsembleModel
        test_data: TestDataFrame
        
    Returns:
        SubmissionFile with validated predictions
        
    Raises:
        ValueError: If validation fails
        
    Side Effects:
        Saves to Files/submissions/{datetime}_{commit}.csv
    """
```

---

## 4. Validation Checkpoints

### 4.1 Data Quality Gates

| Checkpoint | Stage | Validation | Action if Failed |
|-----------|-------|-----------|-----------------|
| Load validation | data_loader | Shape, dtypes, unique_id format | Raise FileNotFoundError or ValueError |
| Missing value check | data_loader | Missing % per feature | Log and document, proceed with awareness |
| Preprocessing gate | preprocessor | No NaN after imputation | Raise ValueError, debug imputation |
| Scaling validation | preprocessor | Numeric features scaled [-5, 5] | Raise ValueError, check scaler params |
| CV fold check | preprocessor | Stratification, no overlap | Raise ValueError, inspect fold logic |
| Feature engineering | feature_engineer | No new NaNs, feature registry complete | Raise ValueError, validate transformations |
| Encoding validation | feature_engineer | Categorical cardinality matches registry | Log warning, may indicate leakage |

### 4.2 Model Quality Gates

| Checkpoint | Stage | Validation | Action if Failed |
|-----------|-------|-----------|-----------------|
| CV score range | models.train | CV scores in [0.0, 1.0] | Raise ValueError |
| Train-val gap | models.train | val_score within 5% of train_score | Log warning, may indicate underfitting |
| Ensemble improvement | ensemble.combine | Ensemble > best base model | Raise ValueError, reconsider ensemble |
| Submission format | submission.generate | Row count, columns, predictions [0, 1] | Raise ValueError, block submission |
| Prediction alignment | submission.generate | Test unique_id order matches | Raise ValueError, check alignment |

---

## 5. Phase 1 Outputs (Deliverables)

✅ **data-model.md** — THIS DOCUMENT (Data entities, validation, relationships)

⏳ **contracts/**:
- `data-loader.md` — data_loader module API contract
- `preprocessor.md` — preprocessor module API contract  
- `feature-engineer.md` — feature_engineer module API contract
- `models.md` — models module API contract
- `hyperparameter-tuner.md` — hyperparameter_tuner module API contract
- `ensemble.md` — ensemble module API contract
- `submission.md` — submission module API contract

⏳ **quickstart.md** — Phase 2 implementation quick start guide

---

## 6. Key Design Decisions

### 6.1 Why PreprocessedDataFrame is Separate?

**Decision**: PreprocessedDataFrame contains both train, val, AND test data

**Rationale**:
- Ensures same transformations applied to all subsets (no leakage)
- Preserves fitted scalers/encoders for reproducibility
- Enables multiple models to train on identical preprocessing
- Simplifies API (single object passed to models.train())

**Alternative Rejected**: Separate train/val/test preprocessing
- Rationale: Would risk leakage if dev forgets to fit on train only

---

### 6.2 Why EnsembleModel Inherits from TrainedModel?

**Decision**: EnsembleModel extends TrainedModel instead of standalone class

**Rationale**:
- Ensemble is just another TrainedModel from downstream consumer perspective
- Enables chaining: ensemble → submission.generate() same as single model
- Avoids duplicate validation logic
- Follows Liskov Substitution Principle

---

### 6.3 Why Metadata includes git_commit?

**Decision**: Each TrainedModel stores git commit hash

**Rationale**:
- Principle VII (Submission & Reproducibility) requires regeneration proof
- Enables exact code replay: git checkout {commit}, run training, get same results
- Distinguishes different experimental versions
- Enables traceability for audit

---

## 7. Relationships Diagram

```
                TrainingDataFrame
                      ↓
              data_loader.load()
                      ↓
            PreprocessedDataFrame ← TestDataFrame
           /      |      \
      models.train() |  feature_engineer()
         /          |        \
    TrainedModel[]  |  feature_registry
       |      |     |
    base1  base2   ...
       ↓      ↓
    ensemble.combine()
         ↓
    EnsembleModel
    (extends TrainedModel)
         ↓
 submission.generate()
         ↓
   SubmissionFile
```

---

## 8. Validation Rule Matrix

| Entity | Field | Type | Constraint | Error Type |
|--------|-------|------|-----------|-----------|
| TrainingDataFrame | row_count | int | == 33,610 | ValueError |
| TrainingDataFrame | column_count | int | == 13 | ValueError |
| TrainingDataFrame | y_train values | set | {0, 1} | ValueError |
| PreprocessedDataFrame | X_train NaN | int | == 0 | ValueError |
| PreprocessedDataFrame | CV folds | int | == 5 | ValueError |
| TrainedModel | cv_scores length | int | == 5 | ValueError |
| TrainedModel | cv_scores range | float | [0.0, 1.0] | ValueError |
| EnsembleModel | base_models | List | len >= 2 | ValueError |
| EnsembleModel | ensemble_weights | Dict | sum(values) == 1.0 | ValueError |
| SubmissionFile | unique_id count | int | == 10,087 | ValueError |
| SubmissionFile | predictions range | float | [0.0, 1.0] | ValueError |

---

**Phase 1 Status**: ✅ **DESIGN COMPLETE**

**Next Phase**: Phase 1 Continuation - Generate API contracts (`.specify/contracts/`)

---

**Document Version**: 1.0.0  
**Date**: 2025-11-13  
**Branch**: `001-ml-pipeline`
