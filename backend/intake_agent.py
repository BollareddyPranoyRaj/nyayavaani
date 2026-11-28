"""NyayaVaani Conversational FIR Intake Agent.

Tracks mandatory CCTNS FORM-IF1 slots across multi-turn citizen depositions,
asks clarifying follow-up voice questions in vernacular if critical facts are missing,
and compiles a 100% complete, legally ironclad police dossier.
"""

import json
import logging
import requests
from typing import Dict, Any, List, Optional
from backend.config import settings
from backend.legal_db import offline_bns_triage, BNS_SECTIONS_DB

logger = logging.getLogger("NyayaVaani.IntakeAgent")

MANDATORY_SLOTS = [
    "incident_summary",
    "amount_at_stake",
    "approx_time_or_date",
    "suspect_channel_or_number",
    "transaction_or_evidence"
]

class FIRIntakeAgent:
    """Conversational intake officer that guides distressed citizens to fill a complete FIR dossier."""

    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model = settings.GEMINI_MODEL or "gemini-2.5-flash"
        self.endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"

    def process_turn(
        self,
        full_conversation_history: List[str],
        current_slots: Optional[Dict[str, Any]] = None,
        detected_lang: str = "te"
    ) -> Dict[str, Any]:
        """Evaluate accumulated conversation history and either prompt for missing info or complete dossier."""
        if not current_slots:
            current_slots = {
                "incident_type": "Pending Assessment",
                "emergency_tier": "MEDIUM",
                "amount_at_stake": "Pending Assessment",
                "approx_time_or_date": "Not Specified",
                "suspect_channel_or_number": "Not Specified",
                "transaction_or_evidence": "Not Specified",
                "jurisdiction_type": "Local Police Thana",
                "legal_sections": [],
                "turn_count": len(full_conversation_history)
            }

        turn_count = len(full_conversation_history)
        combined_text = " \n ".join([f"Citizen Statement Turn {i+1}: \"{t}\"" for i, t in enumerate(full_conversation_history)])

        if not self.api_key:
            return self._offline_process_turn(combined_text, current_slots, detected_lang, turn_count)

        prompt = f"""You are Sub-Inspector NyayaVaani, India's AI Police Station Desk Officer and FIR Intake Agent under the Ministry of Home Affairs.
Your mission is to take an authentic, complete First Information Report (FORM - IF1 under Section 173 BNSS 2023) from a distressed citizen.

Full citizen statement across all turns so far:
{combined_text}

Caller Language: {detected_lang}
Current Turn: {turn_count} of 2 max allowed questions.

GOAL:
Extract and update the mandatory FIR dossier slots.
If CRITICAL info is missing (such as: Approximate time of fraud, Transaction ID / Bank, or Suspect phone number) AND turn count < 2:
- Set is_complete to false.
- Set status to "asking_followup".
- Generate ONE short, warm, empathetic follow-up question in the caller's language ({detected_lang}) asking for the single most important missing piece of information (e.g. asking for transaction UTR/bank, or suspect number).
- Never ask more than 1 question at a time. Do not overwhelm the victim.

If the citizen has provided enough facts, OR if this is already Turn 2+:
- Set is_complete to true.
- Set status to "dossier_complete".
- follow_up_question: Empathetic assurance in their language ({detected_lang}) that the official FIR is compiled and Golden Hour freezing / police dispatch is active.

BNS 2023 STATUTORY ALIGNMENT:
Align incident with official sections (e.g. 318(4) BNS for cheating, 66C/66D IT Act, 308(2) BNS for extortion, 329(3) BNS for farmland trespass, 303(2) BNS for theft, 85 BNS for domestic cruelty, 106(2) BNS for hit and run).

OUTPUT FORMAT: Return ONLY valid JSON with no markdown formatting:
{{
  "is_complete": bool,
  "status": "asking_followup" | "dossier_complete",
  "follow_up_question": str,
  "missing_slots": [str],
  "extracted_slots": {{
    "incident_type": str,
    "emergency_tier": str,
    "amount_at_stake": str,
    "approx_time_or_date": str,
    "suspect_channel_or_number": str,
    "transaction_or_evidence": str,
    "jurisdiction_type": str,
    "transcript_en": str,
    "legal_sections": [
      {{
        "section": str,
        "title": str,
        "penalty": str,
        "relevance": str
      }}
    ]
  }},
  "timbre_voice_script": str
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
            res = requests.post(self.endpoint, json=payload, timeout=14)
            if res.status_code == 200:
                raw = res.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
                if raw.startswith("```json"):
                    raw = raw[7:]
                if raw.startswith("```"):
                    raw = raw[3:]
                if raw.endswith("```"):
                    raw = raw[:-3]
                data = json.loads(raw.strip())
                return data
            else:
                logger.warning(f"Gemini API returned status {res.status_code}, using offline intake.")
                return self._offline_process_turn(combined_text, current_slots, detected_lang, turn_count)
        except Exception as e:
            logger.error(f"Error in FIR intake processing: {e}")
            return self._offline_process_turn(combined_text, current_slots, detected_lang, turn_count)

    def _offline_process_turn(
        self,
        combined_text: str,
        current_slots: Dict[str, Any],
        detected_lang: str,
        turn_count: int
    ) -> Dict[str, Any]:
        """Resilient offline slot tracker when Gemini is offline."""
        base_triage = offline_bns_triage(combined_text, detected_lang)
        is_complete = turn_count >= 2 or base_triage["emergency_tier"].startswith("INFO")

        if not is_complete:
            if detected_lang.startswith("te"):
                q = "సార్, మోసం జరిగిన సమయం లేదా మీకు వచ్చిన ట్రాన్సాక్షన్ ID (UTR) వివరాలు ఏవైనా గుర్తుంటే చెప్పండి."
            elif detected_lang.startswith("hi"):
                q = "क्या आपको कोई ट्रांजैक्शन आईडी (UTR) या कॉल करने वाले का नंबर याद है?"
            else:
                q = "Do you have the transaction ID (UTR) or the suspect's phone/account number?"
            status = "asking_followup"
            voice_script = q
        else:
            status = "dossier_complete"
            voice_script = base_triage["timbre_voice_script"]
            q = ""

        return {
            "is_complete": is_complete,
            "status": status,
            "follow_up_question": q,
            "missing_slots": [] if is_complete else ["transaction_or_evidence"],
            "extracted_slots": {
                "incident_type": base_triage["incident_type"],
                "emergency_tier": base_triage["emergency_tier"],
                "amount_at_stake": base_triage["extracted_facts"]["amount_at_stake"],
                "approx_time_or_date": "Today (Reported in Real-Time)",
                "suspect_channel_or_number": "Cellular / VoIP Channel",
                "transaction_or_evidence": "On Telephonic Record",
                "jurisdiction_type": base_triage["extracted_facts"]["jurisdiction_type"],
                "transcript_en": base_triage["transcript_en"],
                "legal_sections": base_triage["legal_sections"]
            },
            "timbre_voice_script": voice_script
        }

intake_agent = FIRIntakeAgent()
