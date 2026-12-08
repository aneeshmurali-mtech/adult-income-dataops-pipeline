# API-Driven Cloud Native Solutions – Assignment 1

## Project Overview

This project implements a cloud-based Data Science and ML application using the UCI Adult Census Income dataset.

## Business Problem

Identify the education and employment factors associated with income levels to help inform workforce training programs.

## Group Details

**Group ID:** To be added

The following group members are contributors authorized to commit to the `main` branch:

| Name | Email | Contribution |
|---|---|---|
| SHAKTHI GANESH R | 2025aa05472@wilp.bits-pilani.ac.in |
| MOUNICA M | 2025aa05541@wilp.bits-pilani.ac.in |
| VANMATHI M | 2025aa05692@wilp.bits-pilani.ac.in |
| ANEESH MURALI | 2025aa05834@wilp.bits-pilani.ac.in |

The analysis describes associations in this historical dataset, not causal relationships, and should not be used to make decisions about individuals.

The project covers:
- Data preprocessing and missing-value handling.
- Exploratory Data Analysis (EDA).
- Feature encoding and feature importance analysis.
- Automated DataOps pipeline using Prefect.
- Prefect Cloud integration for workflow scheduling and monitoring.
- Prefect Cloud API integration to retrieve flow, deployment, and flow-run details.

## Project Structure

```text
adult-income-dataops-pipeline/
│
├── data/
│   ├── adult.csv
│   └── adult_processed.csv
│
├── outputs/
│   ├── Preprocessing reports
│   ├── EDA charts
│   ├── Correlation analysis
│   └── Feature importance reports
│
├── src/
│   ├── download_data.py
│   ├── inspect_data.py
│   ├── preprocess.py
│   ├── eda.py
│   ├── pipeline.py
│   └── api_client.py
│
├── reports/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.10 or later
- Internet connection
- Prefect Cloud account (for cloud pipeline monitoring and API testing)

## Environment Setup

### 1. Clone or extract the project

Open PowerShell in the project root directory.

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks virtual environment activation, execute:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

### 4. Upgrade pip

```powershell
python -m pip install --upgrade pip
```

### 5. Install project dependencies

```powershell
pip install -r requirements.txt
```

## Running the Application

Run the following commands from the project root directory.

### 1. Data Preprocessing

```powershell
python -m src.preprocess
```

Performs:
- Dataset loading and inspection.
- Missing-value identification.
- Numerical and categorical imputation.
- Numerical feature normalization.
- Generation of preprocessing reports.
- Saving the processed dataset.

### 2. Exploratory Data Analysis

```powershell
python -m src.eda
```

Performs:
- Summary statistics and correlation analysis.
- Univariate and bivariate analysis.
- Age-group binning.
- Categorical feature encoding.
- Feature importance analysis.
- Generation of charts and reports.

### 3. Automated DataOps Pipeline

```powershell
python -m src.pipeline
```

Starts the Prefect flow serving process and registers the deployment with an automated interval of 2 minutes.

Keep this terminal running for scheduled executions.

The pipeline automates:
1. Data preprocessing.
2. Exploratory Data Analysis.

### 4. Prefect Cloud Dashboard

Deployment: **adult-income-dataops-deployment**

Flow: **adult-income-dataops-pipeline**

Schedule: **Every 2 minutes (UTC)**

[Open Prefect Cloud Deployment](https://app.prefect.cloud/account/db4d2c7d-112d-450c-9903-88c3b39f216b/workspace/b9e9401a-6da5-49b8-80ae-bab375993316/deployments/deployment/09e3aa8f-802e-4f58-92ff-3fa5454743ea)

Note: The deployment uses Prefect's `.serve()` mechanism. The machine running the pipeline must remain online with the serving process active for scheduled executions.

### 5. Prefect Cloud API Testing

Configure the Prefect Cloud credentials before running the API client.

Copy `.env.example` to `.env` in the project root and replace the placeholder values with your Prefect Cloud credentials.

```env
PREFECT_API_KEY=your_prefect_api_key
PREFECT_ACCOUNT_ID=your_account_id
PREFECT_WORKSPACE_ID=your_workspace_id
```

Run:

```powershell
python -m src.api_client
```

The API client demonstrates four operations:

1. Retrieve flow details.
2. Retrieve deployment details.
3. Retrieve flow-run details.
4. Retrieve an individual flow run.

Successful API responses return HTTP status code `200`.

**Security:** Never commit or share the `.env` file or Prefect API key.

## Generated Outputs

The `outputs/` directory contains:
- Missing-value reports.
- Summary statistics.
- Data-type information.
- Correlation matrix and heatmap.
- Age and income distribution charts.
- Bivariate analysis charts.
- Encoded feature information.
- Feature importance reports and visualization.
- EDA summary.

## Dataset

**UCI Adult Census Income Dataset**

Source: https://archive.ics.uci.edu/dataset/2/adult

The dataset contains demographic and employment-related attributes used to analyze income categories.

## Notes

- Run all commands from the `Assignment1` project root.
- Activate the virtual environment before executing Python modules.
- The `data/` and `outputs/` directories contain the original dataset, processed dataset, and generated results.
- Preprocessing and EDA can be executed independently or through the Prefect pipeline.
- Prefect Cloud API testing requires valid credentials and workspace access.