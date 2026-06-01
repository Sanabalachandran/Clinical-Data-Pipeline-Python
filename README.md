# Modular Clinical Data Normalization Pipeline

## 📌 Overview
This repository contains a modular Python pipeline engineered using **Pandas** and **NumPy** to ingest, clean, and standardize heterogeneous clinical laboratory datasets. The pipeline explicitly targets data quality anomalies such as missing physiological variables and conflicting international unit metrics (converting $\text{mg/dL}$ to $\text{mmol/L}$).

## 🛠️ Data Engineering Core Competencies
* **Vectorized Data Transformations:** Implementing `np.where` operations for high-velocity clinical rule enforcement.
* **Granular Missing Value Architecture:** Isolating and managing structural nulls via subset-specific `dropna()` constraints rather than biasing datasets with broad replacements.
* **Row-Wise Variable Mapping:** Utilizing Lambda/Apply maps to execute robust mathematical unit conversions dynamically across row boundaries.
* **Modular Code Topology:** Abstracting discrete data processing steps into testable, clean functions rather than unstructured scripts.
