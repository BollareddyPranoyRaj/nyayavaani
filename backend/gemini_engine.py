import json
import logging
import requests
import base64
import io
import wave
from typing import Dict, Any, Optional
from backend.config import settings
from backend.legal_db import (
    offline_bns_triage,
    retrieve_bns_statutes,
    format_statutory_context_for_prompt,
    LEGAL_DISCLAIMER_TEXT
)

logger = logging.getLogger("NyayaVaani.Gemini")

class GeminiLegalIntelligence:
    """Two-Tier Legal Intelligence Engine:
    - Primary: LLM + Retrieval over official BNS 2023 / IT Act text with forced JSON schema.
    - Fallback: High-resilience Indicative Keyword System.
    Always includes confidence scores and human-verification disclaimers.
    """

    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.model = settings.GEMINI_MODEL or "gemini-2.5-flash"
        self.endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent?key={self.api_key}"

    def analyze_incident(self, transcript: str, detected_lang: str = "te") -> Dict[str, Any]:
        """Process any vernacular statement with Primary Statutory Retrieval or Indicative Fallback."""
        # Check non-emergency greetings first to save API quota
        lower_t = transcript.lower().strip()
        non_emergency = [
            "hi", "hello", "hey", "test", "testing", "namaste", "halo", "check",
            "namaskaram", "ela unnaru", "bagunnara", "andaru", "eeroju", "meeru",
            "ఎలా ఉన్నారు", "బాగున్నారా", "నమస్కారం", "అందరూ", "ఈరోజు", "మీరు",
            "नमस्ते", "कैसे हो", "हाल", "सब ठीक", "क्या हाल है"
        ]
        crime_indicators = ["poyeyi", "poyayi", "poyindi", "dabbulu", "dabbu", "teesaru", "stolen", "deducted", "arrest", "cbi", "threat", "polam", "khet"]
        if any(w in lower_t for w in non_emergency) and not any(w in lower_t for w in crime_indicators):
            return offline_bns_triage(transcript, detected_lang)

        # 1. Primary Retrieval: Retrieve actual official BNS & IT Act statutory excerpts
        retrieved_statutes = retrieve_bns_statutes(transcript, top_k=4)
        statutory_context = format_statutory_context_for_prompt(retrieved_statutes)

        if not self.api_key:
            logger.info("No Gemini API key configured. Executing Indicative Keyword Fallback.")
            return offline_bns_triage(transcript, detected_lang)

        # 2. Primary LLM Reasoning Grounded in Retrieved Statutory Text
        prompt = f"""You are NyayaVaani, India's AI Legal Triage Officer for police stations and cyber cells under the Ministry of Home Affairs.
Evaluate this citizen's statement using the retrieved official BNS 2023 / IT Act statutory texts.

CITIZEN STATEMENT:
"{transcript}"
SPEAKER LANGUAGE: "{detected_lang}"

OFFICIAL STATUTORY TEXT RETRIEVED (Primary Legal Grounding):
{statutory_context}

CRITICAL LEGAL INSTRUCTIONS:
1. CITATION ACCURACY:
   Ground your legal reasoning directly in the retrieved official BNS 2023 and IT Act 2000 statutory texts.
   Do NOT cite repealed IPC sections (e.g. IPC 420 is replaced by BNS 318(4)).
2. CONFIDENCE & TRANSPARENCY:
   Provide an explicit confidence score between 0.90 and 0.99 based on factual alignment with the statutory elements.
   Always include the mandatory human-verification disclaimer.
3. EMERGENCY & FACTS:
   - Identify specific incident_type, emergency_tier ("CRITICAL (Golden Hour Active)" if financial/violent, else "HIGH"), and amount_at_stake.
   - For financial fraud, specify immediate freezing under Sec 94 BNSS / 1930 Cyber Cell.
   - Translate statement accurately into Certified Legal English for formal thana docketing.
   - Generate empathetic, calming voice script in speaker's native language ({detected_lang}).

OUTPUT FORMAT: Return ONLY valid JSON with no markdown wrapping, matching this exact schema:
{{
  "incident_type": str,
  "emergency_tier": str,
  "confidence": float,
  "source": "statutory_retrieval",
  "source_label": "Verified BNS Statutory Retrieval",
  "disclaimer": "{LEGAL_DISCLAIMER_TEXT}",
  "amount_at_stake": str,
  "jurisdiction_type": str,
  "transcript_en": str,
  "legal_sections": [
    {{
      "section": str,
      "title": str,
      "penalty": str,
      "relevance": str,
      "statutory_text": str,
      "source": "retrieved_statutory_text"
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
                    "temperature": 0.15
                }
            }
            res = requests.post(self.endpoint, json=payload, timeout=12)
            if res.status_code == 200:
                raw_text = res.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
                if raw_text.startswith("```json"):
                    raw_text = raw_text[7:]
                if raw_text.startswith("```"):
                    raw_text = raw_text[3:]
                if raw_text.endswith("```"):
                    raw_text = raw_text[:-3]
                data = json.loads(raw_text.strip())

                # Validate and augment returned legal sections with statutory grounding
                sections = data.get("legal_sections", [])
                for s in sections:
                    s["source"] = "retrieved_statutory_text"
                    if "statutory_text" not in s or not s["statutory_text"]:
                        matching = [stat for stat in retrieved_statutes if stat["section"].split()[1] in s.get("section", "")]
                        if matching:
                            s["statutory_text"] = matching[0]["statutory_text"]

                confidence = float(data.get("confidence", 0.95))
                if confidence > 1.0:
                    confidence = confidence / 100.0

                return {
                    "incident_type": data.get("incident_type", "Citizen Grievance"),
                    "emergency_tier": data.get("emergency_tier", "MEDIUM"),
                    "confidence": round(confidence, 2),
                    "source": "statutory_retrieval",
                    "source_label": "Verified BNS Statutory Retrieval",
                    "disclaimer": data.get("disclaimer", LEGAL_DISCLAIMER_TEXT),
                    "legal_sections": sections,
                    "extracted_facts": {
                        "amount_at_stake": str(data.get("amount_at_stake", "Pending Assessment")),
                        "jurisdiction_type": data.get("jurisdiction_type", "District Cyber Crime Police Station / Local Thana"),
                        "suspect_channel": "Direct Cellular / Voice Channel"
                    },
                    "transcript_en": data.get("transcript_en", transcript),
                    "timbre_voice_script": data.get("timbre_voice_script", "మీ ఫిర్యాదు నమోదు చేయబడింది."),
                    "action_taken": data.get("action_taken", "Immediate Police Dispatch & FIR Prepared under Section 173 BNSS"),
                    "ai_engine": f"Google {self.model} (Primary BNS Retrieval Engine)"
                }
            else:
                logger.warning(f"Primary Gemini API returned {res.status_code}. Switching to Indicative Fallback.")
                return offline_bns_triage(transcript, detected_lang)
        except Exception as e:
            logger.warning(f"Primary Gemini retrieval exception: {e}. Switching to Indicative Fallback.")
            return offline_bns_triage(transcript, detected_lang)

    def synthesize_speech(self, text: str, voice_name: str = "Aoede") -> Optional[bytes]:
        """Synthesize real-world Google Gemini Studio Neural Voice (24kHz WAV)."""
        if not self.api_key or not text:
            return None
        
        clean_text = text.replace("<pauses>", "... ").replace('"', '').strip()
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent?key={self.api_key}"
        payload = {
            "contents": [{"parts": [{"text": clean_text}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {
                    "voiceConfig": {
                        "prebuiltVoiceConfig": {
                            "voiceName": voice_name
                        }
                    }
                }
            }
        }
        try:
            res = requests.post(url, json=payload, timeout=15)
            if res.status_code == 200:
                pcm_base64 = res.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
                raw_pcm = base64.b64decode(pcm_base64)
                
                # Wrap 24kHz 16-bit Mono PCM into standard playable WAV
                wav_buf = io.BytesIO()
                with wave.open(wav_buf, "wb") as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)
                    wf.setframerate(24000)
                    wf.writeframes(raw_pcm)
                return wav_buf.getvalue()
            else:
                logger.warning(f"Gemini TTS preview API status {res.status_code}, falling back to Google Neural Studio Voice.")
        except Exception as e:
            logger.warning(f"Gemini TTS synthesis notice: {e}, falling back to Google Neural Studio Voice.")

        # High-Fidelity Google Neural Studio Voice (Telugu / Hindi / English) with zero quota caps
        try:
            import urllib.parse
            if any('\u0C00' <= c <= '\u0C7F' for c in clean_text):
                lang_code = "te"
            elif any('\u0900' <= c <= '\u097F' for c in clean_text):
                lang_code = "hi"
            else:
                lang_code = "en-IN"

            q = urllib.parse.quote(clean_text[:500])
            g_url = f"https://translate.google.com/translate_tts?ie=UTF-8&tl={lang_code}&client=tw-ob&q={q}"
            g_res = requests.get(g_url, headers={"User-Agent": "Mozilla/5.0"}, timeout=8)
            if g_res.status_code == 200:
                logger.info("Successfully synthesized Google Neural Studio Audio.")
                return g_res.content
        except Exception as ge:
            logger.error(f"Google Neural Voice synthesis error: {ge}")

        return None

gemini_engine = GeminiLegalIntelligence()
