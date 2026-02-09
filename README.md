# 🔍 Hybrid Financial Fraud Detection

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15+-orange.svg)](https://tensorflow.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3+-green.svg)](https://scikit-learn.org)
[![Gemini](https://img.shields.io/badge/Gemini-AI-4285F4.svg)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An end-to-end **hybrid machine learning system** for detecting financial fraud, combining unsupervised anomaly detection with deep learning and GenAI-powered report generation.

---

## 🎯 Project Overview

This project implements a **two-layer fraud detection pipeline** that mirrors real-world financial crime systems:

| Layer | Model | Target | Detection Type |
|-------|-------|--------|----------------|
| **Application Fraud** | Isolation Forest | KYC/Onboarding | Bot rings, synthetic IDs, risky profiles |
| **Transaction Fraud** | LSTM Autoencoder | Behavioral Patterns | Money laundering, account draining |
| **Reporting** | GenAI (Gemini) | Alert Narratives | Automated SAR generation |

### 📊 Performance Highlights

```
┌─────────────────────────────────────────────────────────────┐
│  Isolation Forest (Application Fraud)                       │
│  ─────────────────────────────────────                       │
│  • Ring Detection:    100% (450/450 caught)                 │
│  • Siphon Detection:   7% (false positive aware)            │
│  • Washer Detection:  <1% (by design - behavioral)          │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│  LSTM Autoencoder (Transaction Anomaly)                      │
│  ─────────────────────────────────────                       │
│  • Ring Detection:    100% (450/450)                        │
│  • Siphon Detection:  100% (450/450)                        │
│  • Washer Detection:   79% (475/600)                        │
│  • False Positive:     5% (425/8500 normal flagged)         │
└─────────────────────────────────────────────────────────────┘
```

---

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph Data["📊 Data Layer"]
        GEN["01_data_generation.ipynb"]
        TXN[("Transaction Logs<br/>1.1M records")]
        KYC[("KYC Profiles<br/>50K users")]
    end

    subgraph ML["🤖 Detection Layer"]
        subgraph App["Application Fraud"]
            IF["Isolation Forest"]
            IF_OUT["Bot Rings<br/>Synthetic IDs"]
        end
        subgraph Txn["Transaction Fraud"]
            LSTM["LSTM Autoencoder"]
            LSTM_OUT["Washers<br/>Siphons"]
        end
    end

    subgraph Output["📤 Output Layer"]
        JSON[("JSON Payloads")]
        SAR["GenAI SAR<br/>Generator"]
        REPORT["📄 SAR Reports"]
    end

    GEN --> TXN & KYC
    KYC --> IF --> IF_OUT --> JSON
    TXN --> LSTM --> LSTM_OUT --> JSON
    JSON --> SAR --> REPORT

    style GEN fill:#e1f5fe
    style IF fill:#fff3e0
    style LSTM fill:#fff3e0
    style SAR fill:#f3e5f5
```

---

## 📁 Project Structure

```
hybrid-financial-fraud-detection/
├── 📓 notebook/
│   ├── 01_data_generation.ipynb      # Synthetic data with fraud patterns
│   ├── 02_isolation_forest_fraud_kyc.ipynb  # Application fraud model
│   ├── 03_train_lstm_autoencoder.ipynb      # Transaction anomaly model
│   └── 04_genai_sar_generation.ipynb        # GenAI SAR report demo
├── 📦 model/
│   ├── iso_forest_kyc_model.pkl      # Trained Isolation Forest
│   ├── lstm_autoencoder.keras        # Trained LSTM model
│   ├── lstm_scaler.pkl               # Feature scaler
│   └── lstm_encoder.pkl              # Categorical encoder
├── 📂 payload/
│   ├── app_fraud_payload_*.json      # Application fraud alerts
│   └── gen_ai_payload_*.json         # Transaction fraud alerts
├── � sar_pdfs/                      # Generated SAR report PDFs
├── 🐍 src/
│   ├── sar_generator.py              # GenAI SAR generation module
│   └── sar_pdf_exporter.py           # PDF export for SAR reports
├── 📄 DATA_CARD.md                   # Dataset documentation
├── 📄 requirements.txt               # Dependencies
└── 📄 README.md                      # You are here
```

---

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/yourusername/hybrid-financial-fraud-detection.git
cd hybrid-financial-fraud-detection

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 2. Generate Synthetic Data

```bash
# Run the data generation notebook
jupyter notebook notebook/01_data_generation.ipynb
```

This creates:
- `data/synthetic_data.csv` - 1.1M transaction records
- `data/users_synthetic.csv` - 50K user profiles

### 3. Train Models

```bash
# Train Isolation Forest (Application Fraud)
jupyter notebook notebook/02_isolation_forest_fraud_kyc.ipynb

# Train LSTM Autoencoder (Transaction Anomaly)
jupyter notebook notebook/03_train_lstm_autoencoder.ipynb
```

### 4. Generate SAR Reports (GenAI)

```bash
# Set your API key
set GOOGLE_API_KEY=your_api_key_here  # Windows
# export GOOGLE_API_KEY=your_api_key_here  # Linux/Mac

# Run SAR generation demo
jupyter notebook notebook/04_genai_sar_generation.ipynb
```

---

## 🦠 Fraud Typologies

The system detects four distinct fraud patterns:

### 🔄 The Washer (High-Velocity Laundering)
> Rapid deposit → multiple small trades → quick withdrawal

**Pattern:** Large deposit, 4-8 trades in minutes, 90% withdrawal
**Detection:** LSTM Autoencoder (time delta anomaly)

### 💨 The Siphon (Account Draining)
> Large deposit → immediate full withdrawal

**Pattern:** Deposit ≈ Withdrawal within seconds
**Detection:** LSTM Autoencoder (balance trajectory)

### 🕸️ The Ring (Bot Farm)
> Multiple accounts sharing same device

**Pattern:** 2000+ accounts on single `device_id`
**Detection:** Isolation Forest (device frequency)

### 📧 Application Fraud (Synthetic IDs)
> Disposable emails + young age + high income

**Pattern:** temp-mail.org + age < 22 + income > $80K
**Detection:** Isolation Forest (demographic outlier)

---

## 🤖 GenAI SAR Generation

The system uses **Google Gemini** to convert ML alerts into narrative SAR (Suspicious Activity Report) documents.

### 📄 PDF Generation

Generated SAR narratives can be exported as **professionally formatted PDF documents** using the `sar_pdf_exporter.py` module. PDFs are styled for compliance review and saved to the `sar_pdfs/` directory at the project root.

- Uses `fpdf2` for PDF rendering with custom headers, footers, and section formatting
- Supports batch export of multiple SAR reports in a single run
- Output PDFs are ready for regulatory submission or internal review

### SAR Workflow:

**1. Input (JSON Alert):**
```json
{
  "entity_id": "User_43712",
  "model_signals": {
    "model_type": "LSTM Autoencoder",
    "anomaly_score": 1.4497,
    "reasoning_trace": "High-velocity anomaly. User processed 5 transactions with average gap of 150s."
  }
}
```

**2. Output (SAR Narrative + PDF):**
```
SUSPICIOUS ACTIVITY REPORT
==========================
Subject: User_43712
Date: 2026-02-09

SUMMARY OF SUSPICIOUS ACTIVITY:
Analysis identified high-velocity transaction patterns consistent with 
money laundering behavior. The subject completed 5 transactions within 
12.5 minutes with a total turnover of $681.51...

RECOMMENDED ACTIONS:
1. Enhanced due diligence review
2. Transaction monitoring escalation
3. Consider filing regulatory SAR
```

---

## 📜 License

MIT License - see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- Built with TensorFlow, scikit-learn, and Google Gemini
- Inspired by real-world AML/CFT compliance systems
