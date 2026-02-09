# Hybrid Financial Fraud Detection
"""
A hybrid ML system for financial fraud detection combining:
- Isolation Forest for application/KYC fraud
- LSTM Autoencoder for transaction anomaly detection
- GenAI for automated SAR generation
"""

from .sar_generator import SARGenerator

__version__ = "1.0.0"
__author__ = "Your Name"
