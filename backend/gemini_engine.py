import json
import logging
import requests
from typing import Dict, Any, Optional
from backend.config import settings
from backend.evon_reasoning import evon_engine

logger = logging.getLogger("NyayaVaani.Gemini")

class GeminiLegalIntelligence:
    """State-of-the-art Google Gemini 2.5 Flash Legal Reasoner & Multilingual Triage Engine."""

    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model = settings.GEMINI_MODEL or "gemini-2.5-flash"
        self.endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"

    def analyze_incident(self, transcript: str, detected_lang: str = "te") -> Dict[str, Any]:
        """Process any Indian vernacular transcript with deep legal reasoning and verified BNS citations."""
        if not self.api_key:
            logger.warning("No Gemini API key configured, falling back to local Evon engine.")
            return evon_engine.analyze_incident(transcript, detected_lang)

        prompt = f"""You are NyayaVaani, India's premier AI Telephonic First-Responder and Legal Triage Officer for police stations and cyber cells under the Ministry of Home Affairs.
You specialize in Bharatiya Nyaya Sanhita (BNS 2023), Bharatiya Nagarik Suraksha Sanhita (BNSS 2023), and the Information Technology Act 2000.

Evaluate this citizen's statement:
Statement: "{transcript}"
Speaker Language: "{detected_lang}"

CRITICAL RULES:
1. NON-EMERGENCY / GREETINGS:
   If the speaker is just saying hello, asking how everyone is, doing a mic test, or casual chit-chat (e.g., "hi", "hello", "how are you", "ela unnaru", "bagunnara", "namaskaram", "kya haal hai"):
   - incident_type: "Voice Test / Non-Emergency Statement"
   - emergency_tier: "INFO (No Crime Reported)"
   - amount_at_stake: "₹0 (No Financial Loss)"
   - jurisdiction_type: "Public Assistance / General Police Helpdesk"
   - legal_sections: [] (MUST BE EMPTY ARRAY)
   - transcript_en: Accurate English translation of their friendly greeting
   - timbre_voice_script: A warm, polite greeting in their language acknowledging their voice and asking if they have an emergency to report.
   - action_taken: "Citizen Line Verified • Ready for Statement"

2. REAL CRIMES & EMERGENCIES (Financial Cyber Fraud, UPI Scam, Theft, Extortion, Land Threat, Domestic Harassment):
   - incident_type: Specific legal incident title (e.g., "Unauthorized Bank Deduction & Financial Cyber Fraud" or "Cyber Extortion & Digital Arrest")
   - emergency_tier: "CRITICAL (Golden Hour Active)" if money lost within 24h, else "HIGH" or "MEDIUM"
   - amount_at_stake: Formatted amount if mentioned (e.g. "₹70,000") or "Pending Bank Audit"
   - jurisdiction_type: Specific jurisdictional station (e.g. "District Cyber Crime Police Station / Local Thana" or "Jurisdictional Rural Thana")
   - transcript_en: Certified, professional legal English translation of the complainant's statement
   - legal_sections: Array of 1-3 statutory citations with:
       * section: Exact BNS / IT Act section (e.g., "Section 318(4) BNS 2023", "Section 66C IT Act 2000", "Section 303 BNS 2023")
       * title: Official statutory title
       * penalty: Imprisonment duration and fine under Indian law
       * relevance: Concise explanation of why this section applies to their specific facts
   - timbre_voice_script: Empathetic, calming, reassuring voice guidance in the caller's NATIVE language ({detected_lang}). Explain clearly that an FIR docket has been prepared and urgent steps (like Golden Hour freezing) are active.
   - action_taken: Immediate police/cybercell action (e.g. "Golden Hour Account Freezing Notice Prepared under Sec 173 BNSS")

OUTPUT FORMAT: Return ONLY valid JSON with no markdown wrapping, matching these exact keys:
{{
  "incident_type": str,
  "emergency_tier": str,
  "amount_at_stake": str,
  "jurisdiction_type": str,
  "transcript_en": str,
  "legal_sections": [
    {{
      "section": str,
      "title": str,
      "penalty": str,
      "relevance": str
    }}
  ],
  "timbre_voice_script": str,
  "action_taken": str
}}
"""
        try:
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {
                    "responseMimeType": "application/json",
                    "temperature": 0.2
                }
            }
            res = requests.post(self.endpoint, json=payload, timeout=12)
            if res.status_code == 200:
                raw_text = res.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
                # Clean any stray markdown
                if raw_text.startswith("```json"):
                    raw_text = raw_text[7:]
                if raw_text.startswith("```"):
                    raw_text = raw_text[3:]
                if raw_text.endswith("```"):
                    raw_text = raw_text[:-3]
                data = json.loads(raw_text.strip())
                
                # Format response to match NyayaVaani pipeline structure
                return {
                    "incident_type": data.get("incident_type", "Citizen Grievance"),
                    "emergency_tier": data.get("emergency_tier", "MEDIUM"),
                    "legal_sections": data.get("legal_sections", []),
                    "extracted_facts": {
                        "amount_at_stake": str(data.get("amount_at_stake", "N/A")),
                        "jurisdiction_type": data.get("jurisdiction_type", "Local Police Thana"),
                        "suspect_channel": "Direct Cellular / Voice Channel"
                    },
                    "transcript_en": data.get("transcript_en", transcript),
                    "timbre_voice_script": data.get("timbre_voice_script", "మీ ఫిర్యాదు నమోదు చేయబడింది."),
                    "action_taken": data.get("action_taken", "Immediate Police Dispatch Initiated"),
                    "ai_engine": f"Google {self.model} Multi-Modal Intelligence"
                }
            else:
                logger.error(f"Gemini API returned {res.status_code}: {res.text}")
                return evon_engine.analyze_incident(transcript, detected_lang)
        except Exception as e:
            logger.error(f"Error calling Gemini API: {e}", exc_info=True)
            return evon_engine.analyze_incident(transcript, detected_lang)

gemini_engine = GeminiLegalIntelligence()
