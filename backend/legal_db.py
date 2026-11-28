"""Bharatiya Nyaya Sanhita (BNS 2023) Legal Knowledge Base & Resilient Offline Triage."""

import re
from typing import Dict, Any

BNS_SECTIONS_DB = {
    "digital_arrest_scam": {
        "incident_type": "Cyber Impersonation & Digital Arrest Extortion",
        "emergency_tier": "CRITICAL (Golden Hour Active)",
        "jurisdiction_type": "State Cyber Crime Police Station / Local Thana",
        "sections": [
            {
                "section": "Section 308(2) BNS 2023",
                "title": "Extortion by putting person in fear of injury or legal restraint",
                "penalty": "Rigorous imprisonment up to 7 years and fine",
                "relevance": "Coercing victim into transferring funds under fraudulent threat of immediate arrest / criminal case."
            },
            {
                "section": "Section 318(4) BNS 2023",
                "title": "Cheating and dishonestly inducing delivery of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Impersonating law enforcement officers (CBI/Mumbai Police) to induce fraudulent transfer of ₹85,000."
            },
            {
                "section": "Section 66D IT Act 2000",
                "title": "Punishment for cheating by personation by using computer resource",
                "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
                "relevance": "Using VoIP video calling and communication channels to impersonate police and cyber authorities."
            }
        ]
    },
    "upi_phishing": {
        "incident_type": "Unauthorized Bank Deduction & Financial Cyber Fraud",
        "emergency_tier": "CRITICAL (Golden Hour Active)",
        "jurisdiction_type": "District Cyber Crime Police Station / Local Thana",
        "sections": [
            {
                "section": "Section 318(4) BNS 2023",
                "title": "Cheating and dishonestly inducing delivery of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Fraudulent payment link or fake subsidy QR code sent to victim to siphon funds."
            },
            {
                "section": "Section 66C IT Act 2000",
                "title": "Identity Theft",
                "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
                "relevance": "Victim's payment credentials and UPI credentials manipulated through social engineering."
            }
        ]
    },
    "land_extortion_threat": {
        "incident_type": "Criminal Intimidation & Property Trespass",
        "emergency_tier": "HIGH (Immediate Thana Intervention Required)",
        "jurisdiction_type": "Jurisdictional Rural Thana / Station House Officer",
        "sections": [
            {
                "section": "Section 329(3) BNS 2023",
                "title": "Criminal Trespass with preparation to cause hurt",
                "penalty": "Imprisonment up to 2 years and fine",
                "relevance": "Unlawful entry into agricultural land / survey property with weapons and machinery."
            },
            {
                "section": "Section 351(3) BNS 2023",
                "title": "Criminal Intimidation by threatening death or grievous hurt",
                "penalty": "Imprisonment up to 7 years or fine or both",
                "relevance": "Direct verbal threats to life if complainant does not surrender agricultural parcel."
            }
        ]
    },
    "fake_job_visa_scam": {
        "incident_type": "Employment Fraud & Document Forgery",
        "emergency_tier": "HIGH (Within 24 Hours)",
        "jurisdiction_type": "District Cyber Crime Police Station",
        "sections": [
            {
                "section": "Section 318(4) BNS 2023",
                "title": "Cheating and dishonestly inducing delivery of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Inducing candidate to pay upfront fees against fraudulent job offers."
            },
            {
                "section": "Section 336(3) BNS 2023",
                "title": "Forgery for purpose of cheating",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Creating fake appointment letters and visas using counterfeit corporate emblems."
            }
        ]
    },
    "domestic_harassment": {
        "incident_type": "Cruelty & Domestic Harassment (Sec 85 BNS)",
        "emergency_tier": "CRITICAL (Immediate Physical Safety Protocol)",
        "jurisdiction_type": "Women Police Station / Local Police Thana",
        "sections": [
            {
                "section": "Section 85 BNS 2023",
                "title": "Husband or relative of husband subjecting woman to cruelty",
                "penalty": "Imprisonment up to 3 years and fine",
                "relevance": "Willful conduct and harassment driven by unlawful property/dowry demands."
            },
            {
                "section": "Section 351(2) BNS 2023",
                "title": "Criminal Intimidation",
                "penalty": "Imprisonment up to 2 years or fine",
                "relevance": "Threats of physical violence and injury against complainant."
            }
        ]
    }
}

def offline_bns_triage(transcript: str, detected_lang: str = "te") -> Dict[str, Any]:
    """Lightweight offline rule-based triage if Gemini API is temporarily unavailable."""
    lower_t = transcript.lower()

    # Casual non-emergency greetings
    non_emergency = [
        "hi", "hello", "hey", "test", "testing", "namaste", "halo", "check",
        "namaskaram", "ela unnaru", "bagunnara", "andaru", "eeroju", "meeru",
        "ఎలా ఉన్నారు", "బాగున్నారా", "నమస్కారం", "అందరూ", "ఈరోజు", "మీరు",
        "नमस्ते", "कैसे हो", "हाल", "सब ठीक"
    ]
    crime_words = [
        "arrest", "cbi", "police", "customs", "parcel", "money", "paise", "scam", "fraud",
        "upi", "otp", "phishing", "threat", "dhamki", "kill", "chori", "trespass", "extort",
        "poyayi", "poyeyi", "poyindi", "dabbulu", "dabbu", "teesaru", "kottaru", "polam", "bhayapedithe",
        "कट गए", "पैसे", "खाता", "డబ్బులు", "బ్యాంక్", "పోయాయి", "దొంగతనం"
    ]

    has_crime = any(w in lower_t for w in crime_words)
    is_casual = any(w in lower_t for w in non_emergency) and not has_crime

    if is_casual or not has_crime:
        if detected_lang.startswith("te"):
            voice_script = "నమస్కారం! మీ మాటలు స్పష్టంగా వినిపిస్తున్నాయి. మీకు ఏదైనా సైబర్ మోసం, బ్యాంకు నుండి డబ్బులు పోవడం, లేదా బెదిరింపులు జరిగితే దయచేసి వివరంగా చెప్పండి. న్యాయవాణి మీకు సహాయం చేస్తుంది."
        elif detected_lang.startswith("hi"):
            voice_script = "नमस्ते! आपकी आवाज़ बिल्कुल साफ़ आ रही है। यदि आपके साथ कोई साइबर फ्रॉड, बैंक से पैसे कटना, या कोई धमकी की घटना हुई है, तो कृपया विस्तार से बताएं। न्यायवाणी तुरंत आपकी सहायता करेगी।"
        else:
            voice_script = "Hello! Your voice is clear. If you are experiencing cyber fraud, unauthorized bank deduction, or threats, please state your emergency and NyayaVaani will immediately assist you."

        return {
            "incident_type": "Voice Test / Non-Emergency Statement",
            "emergency_tier": "INFO (No Crime Reported)",
            "legal_sections": [],
            "extracted_facts": {
                "amount_at_stake": "₹0 (No Financial Loss)",
                "jurisdiction_type": "Public Assistance / General Police Helpdesk",
                "suspect_channel": "Direct Voice Input"
            },
            "transcript_en": "Citizen voice check / casual inquiry (No penal offence disclosed).",
            "timbre_voice_script": voice_script,
            "action_taken": "Citizen Voice Line Verified • Ready for Statement",
            "ai_engine": "BNS 2023 Offline Legal Knowledge Base"
        }

    # Match crime category
    if any(w in lower_t for w in ["cbi", "arrest", "skype", "parcel", "customs", "police", "digital arrest", "गिरफ्तार", "अरेस्ट"]):
        matched = BNS_SECTIONS_DB["digital_arrest_scam"]
    elif any(w in lower_t for w in ["land", "property", "khet", "polam", "trespass", "kabza", "kill", "threat", "dhamki", "weapon", "పొలం", "భూమి"]):
        matched = BNS_SECTIONS_DB["land_extortion_threat"]
    elif any(w in lower_t for w in ["job", "visa", "offer letter", "naukri", "नौकरी"]):
        matched = BNS_SECTIONS_DB["fake_job_visa_scam"]
    elif any(w in lower_t for w in ["patni", "pati", "dahej", "violence", "domestic", "दहेज", "హింస"]):
        matched = BNS_SECTIONS_DB["domestic_harassment"]
    else:
        matched = BNS_SECTIONS_DB["upi_phishing"]

    # Extract amount
    digits = re.search(r'(\d{4,7})', lower_t.replace(',', ''))
    amount = f"₹{int(digits.group(1)):,}" if digits else "Pending Assessment"

    if detected_lang.startswith("te"):
        voice_script = "దయచేసి ప్రశాంతంగా ఉండండి. మీ ఫిర్యాదు భారతీయ న్యాయ సంహిత (BNS 2023) కింద నమోదు చేయబడింది మరియు గోల్డెన్ అవర్ చర్యలు ప్రారంభమయ్యాయి."
    elif detected_lang.startswith("hi"):
        voice_script = "कृपया शांत रहें। आपकी शिकायत भारतीय न्याय संहिता (BNS 2023) के तहत दर्ज कर ली गई है और गोल्डन आवर सुरक्षा निर्देश जारी किए जा रहे हैं।"
    else:
        voice_script = "Please stay calm. Your complaint has been registered under Bharatiya Nyaya Sanhita (BNS 2023) and emergency actions are active."

    return {
        "incident_type": matched["incident_type"],
        "emergency_tier": matched["emergency_tier"],
        "legal_sections": matched["sections"],
        "extracted_facts": {
            "amount_at_stake": amount,
            "jurisdiction_type": matched["jurisdiction_type"],
            "suspect_channel": "Direct Cellular / Voice Channel"
        },
        "transcript_en": transcript,
        "timbre_voice_script": voice_script,
        "action_taken": "Immediate Police Dispatch & Golden Hour Notice Prepared",
        "ai_engine": "BNS 2023 Offline Legal Knowledge Base"
    }
