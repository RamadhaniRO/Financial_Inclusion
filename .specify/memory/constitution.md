<!--
SYNC IMPACT REPORT
==================
Version: 1.0.0 (new constitution created)
Ratified: 2025-06-13 | Last Amended: 2025-11-13

Added Sections: 
  - Core Principles (7 principles covering ML competition workflow)
  - Development Workflow & Governance (Amendment procedure, versioning policy, compliance review)
  - Amendment History table

Added Principles (7 total):
  1. Code Quality - PEP 8, type hints, docstrings, git workflow
  2. Testing Standards - Unit, integration, pytest, coverage thresholds, CI automation
  3. Modeling Principles - Baseline first, incremental complexity, reproducibility
  4. Exploratory Data Analysis - Reproducible notebooks, profiling, decision logging
  5. Feature Engineering - Categorical encoding, domain features, importance evaluation
  6. Hyperparameter Tuning & Ensembles - Cross-validation, experiment tracking, ensemble discipline
  7. Submission & Reproducibility - Format validation, artifact persistence, prediction validation

Templates requiring updates:
  - ✅ plan-template.md: No specific constitution references; generic template
  - ✅ spec-template.md: No specific constitution references; generic template
  - ✅ tasks-template.md: Generic task organization aligns with principles
  - ✅ README.md: Project objectives aligned with constitution

Deferred TODOs: None
-->

# Financial Inclusion Prediction Constitution

## Core Principles

### I. Code Quality

**Essential discipline**: All code MUST maintain professional standards to ensure maintainability, reviewability, and long-term sustainability.

- Follow PEP 8 and consistent style using automated tools (`black` for formatting, `flake8` for linting)
- Use type hints for all public functions and document complex interfaces with type annotations
- Keep functions small and single-responsibility; prefer composition over duplication
- Add inline docstrings (Google or NumPy style) for all modules and public functions
- Use git branches for features and write descriptive commit messages (format: `type(scope): description`)
- Code review MUST verify compliance before merge

**Rationale**: Clear, consistent code reduces bugs, accelerates onboarding, and enables confident refactoring as the project evolves.

### II. Testing Standards

**Essential discipline**: Testing is non-negotiable to catch regressions and validate data pipeline integrity.

- Write unit tests for all critical modules: data loading, preprocessing, feature engineering, model wrappers
- Write integration tests covering end-to-end pipeline execution on sample data subsets
- Use `pytest` as the test framework; keep tests fast by mocking heavy I/O operations
- Enforce test coverage threshold for critical modules: **minimum >70%** (data, models, preprocessing)
- Automate test execution in CI (GitHub Actions, GitLab CI, or equivalent) before any merge
- Tests MUST run and pass before code is considered production-ready

**Rationale**: Automated testing catches data anomalies, preprocessing errors, and model regressions early, protecting submission quality.

### III. Modeling Principles

**Essential discipline**: Model development follows a structured progression from simple to complex, ensuring reproducibility and interpretability.

- **Start with interpretable baselines**: Logistic Regression and Decision Trees to establish performance floor
- **Incremental complexity**: RandomForest → XGBoost/LightGBM → Stacking/Ensembles only after baselines are tuned
- **Reproducibility is mandatory**: Set `RANDOM_STATE=42` globally; log all hyperparameters, random seeds, and data splits
- **Artifact persistence**: Save trained models, training metadata (CV scores, hyperparameters), and configurations for reproducibility
- Model MUST be reproducible from saved artifacts and code

**Rationale**: This progression ensures interpretability at each step, catches overfitting early, and guarantees that final submissions can be regenerated from checkpointed models.

### IV. Exploratory Data Analysis (EDA)

**Essential discipline**: EDA findings MUST be reproducible, documented, and drive feature engineering decisions.

- Produce and version reproducible EDA notebooks (Jupyter/JupyterLab) with clear markdown narrative
- Store key plots (distributions, correlations, missing value patterns) for reference and documentation
- Profile target distribution (class balance), missingness patterns, and statistical summaries of key features
- Document all decisions in markdown: which features were created/dropped and why, observed patterns, hypotheses
- EDA insights MUST inform feature engineering and model selection

**Rationale**: Documented EDA provides context for feature choices, prevents redundant analysis, and aids collaboration and reproducibility.

### V. Feature Engineering

**Essential discipline**: Features MUST be intentional, documented, and validated to maximize model performance without data leakage.

- Encode categorical variables using methods appropriate to cardinality: target encoding (high cardinality), frequency encoding, or one-hot (low cardinality)
- Create domain-specific features based on financial inclusion context: age bins/segments, household ratios, employment stability indicators, cellphone access proxies
- Evaluate feature importance using model-agnostic methods (permutation importance) and remove highly collinear features (correlation >0.95)
- Maintain a **feature registry** (mapping original → engineered features) for transparency and reproducibility
- Validate no data leakage between train and test sets during feature creation

**Rationale**: Intentional, validated features reduce noise, improve model interpretability, and protect against leakage errors that invalidate competition submissions.

### VI. Hyperparameter Tuning & Ensembles

**Essential discipline**: Hyperparameter optimization follows structured, reproducible workflows; ensembles only combine stable learners.

- Use cross-validation (Stratified K-Fold with k=5-10) for all hyperparameter tuning to handle class imbalance
- Use CV-aware optimization tools: Optuna, GridSearchCV, or RandomizedSearchCV; seed all searches deterministically
- Track experiments in a simple CSV or dedicated tracker (columns: model, hyperparameters, CV mean, CV std, date, seed)
- **Ensemble constraint**: Build voting/stacking ensembles ONLY after individual base learners are individually tuned and validated
- Ensemble performance MUST exceed all constituent models on held-out validation set

**Rationale**: Structured tuning prevents overfitting to test sets; the ensemble constraint ensures each model contributes unique signal.

### VII. Submission & Reproducibility

**Essential discipline**: Submissions MUST be valid, reproducible, and traceable to exact code and model versions.

- **Format validation**: Submissions MUST match `SampleSubmission.csv` exactly (column names: `unique_id`, `bank_account`; correct ordering and no missing rows)
- **Artifact persistence**: Save code state (git commit hash), trained model files, random seed, and config JSON for every submission
- **Prediction validation**: Final predictions MUST have no missing values, row count MUST match test set, index MUST align with test row order
- **Reproducibility proof**: Any submitted model MUST be regenerable from checkpointed artifacts and code without re-training
- Failed validations MUST block submission until corrected

**Rationale**: Strict submission discipline ensures competition integrity, enables post-submission audits, and prevents disqualifications due to format errors.

## Development Workflow & Governance

### Amendment Procedure

Changes to this constitution MUST follow these steps:

1. **Proposal**: Describe change and rationale in a comment or issue
2. **Review**: At least one team member reviews for impact on current work
3. **Vote**: Consensus required (or designated maintainer approval)
4. **Version Bump**: Increment according to semver rules (MAJOR: incompatible, MINOR: new principles, PATCH: clarifications)
5. **Document**: Log amendment date, change description, and new version in this file's amendment table
6. **Notify**: Update all dependent documentation (templates, README, CI config)

### Versioning Policy

- **MAJOR.MINOR.PATCH** semantic versioning
- **MAJOR**: Backward-incompatible principle removals or redefinitions (team re-alignment required)
- **MINOR**: New principle added, existing principle materially expanded (teams review impact)
- **PATCH**: Clarifications, wording, typo fixes (no semantic changes)

### Compliance Review

- Every sprint, review active work against principles (code review checklist MUST include constitution validation)
- If principle violation found, either fix code or amend constitution with explicit justification
- CI MUST enforce testing principle (no merge without tests); linting tool runs must pass

### Templates & Related Guidance

- `.specify/templates/plan-template.md`: References constitution checks for complexity tracking
- `.specify/templates/spec-template.md`: Aligns user stories with principle-driven requirements
- `.specify/templates/tasks-template.md`: Task organization reflects principle-driven categories
- `README.md`: Summarizes project objectives aligned with principles
- `speckit.constitution.ps1`: Programmatic enforcement of principle scaffolding

## Amendment History

| Date | Change | Reason | Version |
|------|--------|--------|---------|
| 2025-11-13 | Initial constitution | ML competition project governance | 1.0.0 |

---

**Status**: 🟢 Active  
**Version**: 1.0.0 | **Ratified**: 2025-06-13 | **Last Amended**: 2025-11-13  
**Next Review**: After Phase 3 (Model Development) checkpoint
