# Data Card: Hybrid Financial Fraud Detection Dataset

## Dataset Overview

| Property | Value |
|----------|-------|
| **Dataset Name** | Synthetic Financial Crime Dataset |
| **Version** | 1.0 |
| **Created** | 2026-02 |
| **Purpose** | Training fraud detection models for portfolio demonstration |
| **Domain** | Financial Services / Anti-Money Laundering |

---

## Dataset Description

This is a **synthetically generated dataset** designed to simulate realistic financial transaction patterns with injected fraud typologies. It contains two related tables:

1. **Transaction Logs** - 1.1M+ transaction records across 50K users
2. **KYC Profiles** - User metadata and onboarding information

### Why Synthetic?

- **Privacy Safe**: No real customer data is used
- **Controlled Labels**: Ground truth fraud labels are known
- **Balanced Fraud Ratio**: 15% fraud rate for effective training
- **Reproducible**: Can regenerate with `notebook/01_data_generation.ipynb`

---

## Data Schema

### Transaction Logs (`data/synthetic_data.csv`)

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| `user_id` | string | Unique user identifier | `User_12345` |
| `timestamp` | datetime | Transaction timestamp | `2026-01-15 14:30:00` |
| `amount` | float | Transaction amount in USD | `523.45` |
| `txn_type` | string | Transaction type | `DEPOSIT`, `TRADE`, `WITHDRAWAL` |
| `device_id` | string | Device fingerprint | `Dev_789` |
| `typology` | string | **Ground truth label** | `Normal`, `Washer`, `Siphon`, `Ring` |

### KYC Profiles (`data/users_synthetic.csv`)

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| `user_id` | string | Unique user identifier | `User_12345` |
| `kyc_date` | datetime | Account creation date | `2025-12-01 10:00:00` |
| `country` | string | User country code | `UK`, `VN`, `MY` |
| `age` | int | User age | `35` |
| `declared_income` | int | Self-declared annual income | `45000` |
| `email_domain` | string | Email provider domain | `gmail.com`, `temp-mail.org` |
| `initial_risk_rating` | string | KYC risk assessment | `Low`, `Medium`, `High` |
| `signup_device_id` | string | Device used for signup | `device_12345` |
| `is_application_fraud` | int | Application fraud flag (0/1) | `1` for Ring users |

---

## Class Distribution

### Transaction Typologies

| Typology | Count | Percentage | Description |
|----------|-------|------------|-------------|
| **Normal** | 1,062,899 | 96.6% | Legitimate user behavior |
| **Washer** | 24,025 | 2.2% | High-velocity money laundering |
| **Ring** | 9,000 | 0.8% | Bot ring / shared device fraud |
| **Siphon** | 4,500 | 0.4% | Account draining pattern |

### User Distribution

| User Type | Count | Percentage |
|-----------|-------|------------|
| Normal Users | 42,500 | 85% |
| Washer Users | 3,000 | 6% |
| Ring Users | 2,250 | 4.5% |
| Siphon Users | 2,250 | 4.5% |

---

## Fraud Typology Definitions

### 🔄 Washer (High-Velocity Laundering)

**Behavioral Pattern:**
1. Large deposit (~$500)
2. 4-8 rapid trades (1-4 minute gaps)
3. Withdrawal of ~90% within 10 minutes

**Detection Signal:** Abnormally short `time_delta` between transactions

### 💨 Siphon (Account Draining)

**Behavioral Pattern:**
1. Large deposit ($2,000-$5,000)
2. Full withdrawal within 20-90 seconds

**Detection Signal:** High `balance_norm` anomaly, deposit ≈ withdrawal

### 🕸️ Ring (Bot Farm)

**Behavioral Pattern:**
- Multiple users share same `signup_device_id`
- Uses risky email domains (temp-mail.org, 10minutemail.com)
- Country often `VN`, age 18-22

**Detection Signal:** `device_freq` > 2,000, `is_risky_email` = 1

---

## Data Generation Methodology

The data is generated using Python with controlled randomization:

```python
# Key parameters in notebook/01_data_generation.ipynb
NUM_USERS = 50000
FRAUD_RATIO = 0.15  # 15% fraud

# Fraud type distribution within fraud population
# 40% Washers, 30% Siphons, 30% Rings
```

**Temporal Patterns:**
- Normal users: Random 1-48 hour gaps between transactions
- Washers: 1-4 minute gaps (rapid turnover)
- Siphons: 20-90 second gaps (immediate withdrawal)

---

## Known Limitations

1. **Synthetic Data** - Patterns may not capture all real-world fraud complexity
2. **Fixed Fraud Ratio** - 15% is higher than real-world (~0.1-1%)
3. **Single Device per Ring** - Real bot rings may use multiple shared devices
4. **No External Data** - No sanctions lists, IP geolocation, or device intelligence
5. **Simplified Transactions** - Only 3 transaction types (real systems have 20+)

---

## Ethical Considerations

- ✅ **No real customer data** - Fully synthetic
- ✅ **No PII** - No names, addresses, or real identifiers
- ✅ **Research purpose** - Designed for ML training and portfolio demonstration
- ⚠️ **Not for production** - Models trained on this data should not be deployed without real-world validation

---

## Regeneration Instructions

```bash
# 1. Open the data generation notebook
jupyter notebook notebook/01_data_generation.ipynb

# 2. Run all cells
# This creates data/synthetic_data.csv and data/users_synthetic.csv

# 3. Verify output
python -c "import pandas as pd; print(pd.read_csv('data/synthetic_data.csv').shape)"
# Expected: (1100424, 6)
```

---

## License

This dataset is provided under the MIT License for educational and portfolio purposes.
