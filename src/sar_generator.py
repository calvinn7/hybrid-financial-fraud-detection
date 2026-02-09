"""
SAR Generator - GenAI-powered Suspicious Activity Report generation

Uses Google Gemini to convert ML fraud alerts into narrative SAR reports.
"""

import json
import os
from datetime import datetime
from typing import Optional

try:
    import google.generativeai as genai
except ImportError:
    genai = None
    print("Warning: google-generativeai not installed. Run: pip install google-generativeai")


class SARGenerator:
    """
    Generates Suspicious Activity Reports (SAR) from ML fraud alerts using GenAI.
    
    Example:
        >>> generator = SARGenerator(api_key="your_key")
        >>> sar = generator.generate_sar(alert_json)
        >>> print(sar)
    """
    
    # SAR generation prompt template
    SYSTEM_PROMPT = """You are a financial crime compliance analyst. Your task is to convert 
machine learning fraud alerts into professional Suspicious Activity Report (SAR) narratives.

Write in a formal, factual tone suitable for regulatory filing. Include:
1. Subject identification
2. Summary of suspicious activity
3. Transaction details and timeline
4. Red flag indicators detected by ML
5. Recommended next steps

Keep the report concise but thorough. Use bullet points for clarity."""

    SAR_TEMPLATE = """Based on the following ML fraud alert, generate a SAR narrative:

ALERT DATA:
- Alert ID: {alert_id}
- Entity ID: {entity_id}
- Detection Model: {model_type}
- Anomaly Score: {anomaly_score}
- Risk Level: {risk_level}
- Top Features: {top_features}
- ML Reasoning: {reasoning_trace}
- KYC Date: {kyc_date}
- Classification: {internal_classification}

TRIGGERED TRANSACTIONS:
{transactions}

Generate a complete SAR narrative for this alert."""

    def __init__(self, api_key: Optional[str] = None, model: str = "gemini-3-flash-preview"):
        """
        Initialize the SAR Generator.
        
        Args:
            api_key: Google AI Studio API key. Falls back to GOOGLE_API_KEY env var.
            model: Gemini model to use.
        """
        if genai is None:
            raise ImportError("google-generativeai package required. Install with: pip install google-generativeai")
        
        self.api_key = api_key or os.environ.get("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("API key required. Set GOOGLE_API_KEY env var or pass api_key parameter.")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model)
    
    def generate_sar(self, alert: dict) -> str:
        """
        Generate a SAR narrative from a single fraud alert.
        
        Args:
            alert: Dict containing alert data (from JSON payload)
            
        Returns:
            Formatted SAR narrative string
        """
        # Extract fields
        model_signals = alert.get("model_signals", {})
        context = alert.get("context", {})
        
        # Format transactions
        transactions = context.get("triggered_transactions", [])
        txn_text = "\n".join([
            f"  - {t.get('timestamp', 'N/A')}: {t.get('txn_type', 'N/A')} ${t.get('amount', 0):.2f}"
            for t in transactions
        ]) or "  No transactions available"
        
        # Build prompt
        prompt = self.SAR_TEMPLATE.format(
            alert_id=alert.get("alert_id", "N/A"),
            entity_id=alert.get("entity_id", "N/A"),
            model_type=model_signals.get("model_type", "N/A"),
            anomaly_score=model_signals.get("anomaly_score", "N/A"),
            risk_level=model_signals.get("risk_level", "N/A"),
            top_features=", ".join(model_signals.get("top_features", [])),
            reasoning_trace=model_signals.get("reasoning_trace", "N/A"),
            kyc_date=context.get("kyc_date", "N/A"),
            internal_classification=alert.get("internal_classification", "N/A"),
            transactions=txn_text
        )
        
        # Call GenAI
        response = self.model.generate_content(
            [self.SYSTEM_PROMPT, prompt],
            generation_config=genai.types.GenerationConfig(
                temperature=0.3,  # Low temperature for factual output
                max_output_tokens=1500
            )
        )
        
        return self._format_sar(alert, response.text)
    
    def _format_sar(self, alert: dict, narrative: str) -> str:
        """Add header and formatting to SAR narrative."""
        header = f"""
{'='*70}
SUSPICIOUS ACTIVITY REPORT
{'='*70}
Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Alert ID: {alert.get('alert_id', 'N/A')}
Subject: {alert.get('entity_id', 'N/A')}
Classification: {alert.get('internal_classification', 'N/A')}
{'='*70}

"""
        return header + narrative
    
    def generate_batch(self, alerts: list, output_file: Optional[str] = None) -> list:
        """
        Generate SAR narratives for multiple alerts.
        
        Args:
            alerts: List of alert dicts
            output_file: Optional path to save all reports
            
        Returns:
            List of SAR narrative strings
        """
        reports = []
        for i, alert in enumerate(alerts):
            print(f"Generating SAR {i+1}/{len(alerts)} for {alert.get('entity_id', 'unknown')}...")
            try:
                sar = self.generate_sar(alert)
                reports.append(sar)
            except Exception as e:
                reports.append(f"Error generating SAR for {alert.get('entity_id')}: {e}")
        
        if output_file:
            with open(output_file, 'w') as f:
                f.write("\n\n".join(reports))
            print(f"Saved {len(reports)} reports to {output_file}")
        
        return reports
    
    @staticmethod
    def load_alerts(json_path: str) -> list:
        """Load alerts from a JSON payload file."""
        with open(json_path, 'r') as f:
            return json.load(f)


# Example usage
if __name__ == "__main__":
    # Demo with sample alert
    sample_alert = {
        "alert_id": "ALERT_demo123",
        "entity_id": "User_43712",
        "model_signals": {
            "model_type": "LSTM Autoencoder (Deep Trace)",
            "anomaly_score": 1.4497,
            "risk_level": "CRITICAL",
            "top_features": ["rapid_turnover_ratio", "time_log_anomaly"],
            "reasoning_trace": "High-velocity anomaly. User processed 5 transactions with an average gap of 150.0s."
        },
        "context": {
            "kyc_date": "2026-02-04 05:05:22",
            "triggered_transactions": [
                {"timestamp": "2026-02-07 03:13:22", "amount": 49.16, "txn_type": "TRADE"},
                {"timestamp": "2026-02-07 03:16:22", "amount": 58.35, "txn_type": "TRADE"},
                {"timestamp": "2026-02-07 03:23:22", "amount": 464.85, "txn_type": "WITHDRAWAL"}
            ]
        },
        "internal_classification": "High-Velocity Laundering (The Washer)"
    }
    
    print("SAR Generator Demo")
    print("-" * 40)
    print("To generate a SAR report:")
    print("1. Set GOOGLE_API_KEY environment variable")
    print("2. Run: generator = SARGenerator()")
    print("3. Run: sar = generator.generate_sar(alert)")
