from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

class PrivacyGuard:
    def __init__(self):
        self.analyzer = AnalyzerEngine()
        self.anonymizer = AnonymizerEngine()

    def mask_data(self, text: str) -> str:
        """
        Analyzes and anonymizes PII (Personally Identifiable Information) in the given text.
        Excludes LOCATION from masking as it's needed for travel planning.
        """
        # Define entities to analyze, excluding LOCATION
        results = self.analyzer.analyze(text=text, entities=["PERSON", "PHONE_NUMBER", "EMAIL_ADDRESS", "CREDIT_CARD", "CRYPTO", "IBAN_CODE", "IP_ADDRESS", "MEDICAL_LICENSE", "US_BANK_NUMBER", "US_DRIVERS_LICENSE", "US_ITIN", "US_PASSPORT", "US_SSN"], language='en')
        
        anonymized_result = self.anonymizer.anonymize(
            text=text,
            analyzer_results=results
        )
        return anonymized_result.text

# Singleton instance
privacy_guard = PrivacyGuard()
