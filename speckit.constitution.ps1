param(
    [Parameter(Mandatory=$true)][string]$action,
    [Parameter(Mandatory=$true)][string]$subject
)

# Determine project root (script location)
$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$specPath = Join-Path $projectRoot "spec.constitution"

if (-not (Test-Path $specPath)) {
    Write-Error "spec.constitution not found at $specPath"
    exit 1
}

if ($action -ieq 'Create' -and $subject -ieq 'principles') {
    $principles = @"

## Principles

This section was programmatically added to capture core implementation principles requested by the team.

### 1) Code Quality
- Follow PEP 8 and consistent style (use `black` / `flake8` where possible).
- Use type hints for public functions and document complex interfaces.
- Keep functions small and single-responsibility; prefer composition over repetition.
- Add inline docstrings (Google or NumPy style) for all modules and public functions.
- Use git branches for features and descriptive commit messages.

### 2) Testing Standards
- Unit tests for data loading, preprocessing, feature engineering, and model wrappers.
- Integration tests that run a tiny end-to-end pipeline on a sample subset.
- Use pytest and keep tests fast (mock heavy IO where possible).
- Enforce test coverage threshold for critical modules (e.g., >70%).
- Run linters and tests in CI (automate with GitHub Actions or similar).

### 3) Modeling Principles
- Start with interpretable baseline models (Logistic Regression, Decision Tree).
- Incrementally add complexity: RandomForest → XGBoost/LightGBM → Stacking/Ensembles.
- Keep reproducible training by setting `RANDOM_STATE` and logging configs.
- Persist model artifacts and training metadata (hyperparameters, CV scores).

### 4) Exploratory Data Analysis (EDA)
- Produce and store reproducible EDA notebooks and key plots.
- Profile target distribution, missingness, and key feature distributions.
- Log findings and decisions (why features were created or dropped).

### 5) Feature Engineering
- Encode categorical variables with methods appropriate to cardinality (target/frequency/one-hot).
- Create domain-specific features (age bins, household ratios, cellphone access flags).
- Evaluate feature importance and remove highly collinear features.
- Keep a feature registry (mapping original -> engineered features).

### 6) Hyperparameter Tuning & Ensembles
- Use cross-validation (Stratified K-Fold) and CV-aware tuning (Optuna / GridSearchCV).
- Track experiments (simple CSV or experiment tracker) with seeds and CV folds.
- Use ensembles (voting, stacking) only after stable base learners are tuned.

### 7) Submission & Reproducibility
- Ensure submission format matches `SampleSubmission.csv` (column names and ordering).
- Save code, model artifacts, and seed/config so submission can be reproduced.
- Validate final predictions (no missing rows, index alignment with test set).

"@

    Add-Content -Path $specPath -Value $principles -Encoding UTF8
    Write-Output "Appended Principles to $specPath"
    exit 0
} else {
    Write-Error "Unsupported action/subject. Usage: .\speckit.constitution.ps1 Create principles"
    exit 2
}
