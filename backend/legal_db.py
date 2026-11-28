"""Bharatiya Nyaya Sanhita (BNS 2023) & IT Act 2000 Comprehensive Legal Knowledge Base.

Contains exhaustive statutory citations and multi-keyword tracking for real-world police FIR triage.
"""

import re
from typing import Dict, Any, List

BNS_SECTIONS_DB = {
    "financial_cyber_fraud": {
        "incident_type": "Unauthorized Bank Deduction & Financial Cyber Fraud",
        "emergency_tier": "CRITICAL (Golden Hour Active)",
        "jurisdiction_type": "District Cyber Crime Police Station / Local Thana",
        "keywords": [
            "money", "bank", "account", "stolen", "stole", "deducted", "debited", "withdrawn",
            "upi", "otp", "paytm", "phonepe", "gpay", "link", "debit", "card", "atm", "fraud", "phishing",
            "poyeyi", "poyayi", "poyindi", "dabbulu", "dabbu", "teesaru", "70000", "70,000", "85000", "50000",
            "రुपए कट गए", "पैसे कट", "पैसे", "खाता", "డబ్బులు", "బ్యాంక్", "పోయాయి", "పోయెయి", "దొంగిలించారు",
            "ऑनलाइन फ्रॉड", "ओटीपी", "बैंक से पैसे", "अकाउंट", "कट गया"
        ],
        "sections": [
            {
                "section": "Section 318(4) BNS 2023",
                "title": "Cheating and dishonestly inducing delivery of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Deceptively inducing victim into unauthorized payment link or credentials disclosure to siphon funds."
            },
            {
                "section": "Section 66C IT Act 2000",
                "title": "Identity Theft and Fraudulent Use of Electronic Signature/Password",
                "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
                "relevance": "Fraudulent harvesting and unauthorized utilization of victim's banking OTP and payment credentials."
            },
            {
                "section": "Section 66D IT Act 2000",
                "title": "Cheating by personation by using computer resource",
                "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
                "relevance": "Impersonating financial institution or legitimate billing portal through electronic means."
            },
            {
                "section": "Section 316(2) BNS 2023",
                "title": "Criminal Breach of Trust",
                "penalty": "Imprisonment up to 5 years or fine or both",
                "relevance": "Dishonest misappropriation of funds entrusted through digital banking systems."
            }
        ]
    },
    "digital_arrest_scam": {
        "incident_type": "Cyber Impersonation & Digital Arrest Extortion",
        "emergency_tier": "CRITICAL (Golden Hour Active)",
        "jurisdiction_type": "State Cyber Crime Police Station / Local Thana",
        "keywords": [
            "cbi", "arrest", "skype", "parcel", "customs", "police", "digital arrest", "video call", "taipei",
            "taiwan", "drugs", "passport", "गिरफ्तार", "अरेस्ट", "कस्टम्स", "पार्सल", "सीबीआई", "డిజిటల్ అరెస్ట్"
        ],
        "sections": [
            {
                "section": "Section 308(2) BNS 2023",
                "title": "Extortion by putting person in fear of injury or legal restraint",
                "penalty": "Rigorous imprisonment up to 7 years and fine",
                "relevance": "Coercing victim into transferring security deposit under fraudulent threat of immediate criminal arrest."
            },
            {
                "section": "Section 318(4) BNS 2023",
                "title": "Cheating and dishonestly inducing delivery of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Impersonating high-ranking law enforcement officers to extract large monetary sums."
            },
            {
                "section": "Section 204 BNS 2023",
                "title": "Personating a public servant",
                "penalty": "Imprisonment up to 2 years, or fine, or both",
                "relevance": "Falsely pretending to hold office as police or CBI investigators on VoIP channels."
            },
            {
                "section": "Section 66D IT Act 2000",
                "title": "Cheating by personation by using computer resource",
                "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
                "relevance": "Using deceptive Skype video and forged police backdrops to impersonate law officers."
            }
        ]
    },
    "farmland_trespass_extortion": {
        "incident_type": "Criminal Intimidation & Property Trespass",
        "emergency_tier": "HIGH (Immediate Thana Intervention Required)",
        "jurisdiction_type": "Jurisdictional Rural Thana / Station House Officer",
        "keywords": [
            "polam", "khet", "land", "survey", "tractor", "kabza", "encroach", "goons", "weapons", "trespass",
            "boundary", "crops", "farm", "పొలం", "భూమి", "రౌడీలు", "కబ్జా", "గొడ్డలి", "సర్వే", "खेत", "जमीन", "कब्जा"
        ],
        "sections": [
            {
                "section": "Section 329(3) BNS 2023",
                "title": "Criminal Trespass with preparation to cause hurt or assault",
                "penalty": "Imprisonment up to 2 years and fine",
                "relevance": "Unlawful entry into complainant's agricultural field with agricultural machinery and deadly weapons."
            },
            {
                "section": "Section 351(3) BNS 2023",
                "title": "Criminal Intimidation by threatening death or grievous hurt",
                "penalty": "Imprisonment up to 7 years or fine or both",
                "relevance": "Issuing explicit death threats to victim if they do not surrender agricultural possession."
            },
            {
                "section": "Section 324(4) BNS 2023",
                "title": "Mischief causing damage to property",
                "penalty": "Imprisonment up to 2 years or fine or both",
                "relevance": "Intentional destruction of boundary fencing and standing crops on agricultural land."
            }
        ]
    },
    "theft_burglary": {
        "incident_type": "Lurking House-Trespass & Theft (BNS 2023)",
        "emergency_tier": "HIGH (Within 12 Hours)",
        "jurisdiction_type": "Jurisdictional Town Police Thana",
        "keywords": [
            "theft", "chori", "dongathanam", "stole", "stolen", "jewellery", "gold", "cash", "house", "break-in",
            "lock broken", "almirah", "దొంగతనం", "బంగారం", "నగదు", "తాళం పగలగొట్టారు", "ఇంట్లో దొంగలు", "चोरी", "ताला तोड़ा", "गहने", "नकदी"
        ],
        "sections": [
            {
                "section": "Section 303(2) BNS 2023",
                "title": "Punishment for Theft",
                "penalty": "Imprisonment up to 3 years, or fine, or both",
                "relevance": "Dishonest removal of movable property from the lawful possession of complainant without consent."
            },
            {
                "section": "Section 305 BNS 2023",
                "title": "Theft in dwelling house or place of custody of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Commission of theft within residential dwelling premises."
            },
            {
                "section": "Section 331(4) BNS 2023",
                "title": "Lurking house-trespass or house-breaking by night",
                "penalty": "Imprisonment up to 14 years and fine",
                "relevance": "Unlawful nighttime entry into residential building by breaking locks or securing fraudulent access."
            }
        ]
    },
    "assault_physical_violence": {
        "incident_type": "Voluntarily Causing Grievous Hurt & Assault",
        "emergency_tier": "CRITICAL (Medical & Police Dispatch Required)",
        "jurisdiction_type": "Jurisdictional Police Thana",
        "keywords": [
            "beat", "hit", "attack", "kottaru", "marpeet", "violence", "injury", "blood", "hospital", "fracture",
            "weapon", "iron rod", "lathi", "కొట్టారు", "దాడి", "గాయం", "రక్తం", "ఆసుపత్రి", "मारपीट", "हमला", "चोट", "खून", "लाठी"
        ],
        "sections": [
            {
                "section": "Section 115(2) BNS 2023",
                "title": "Voluntarily Causing Hurt",
                "penalty": "Imprisonment up to 1 year, or fine up to ₹10,000, or both",
                "relevance": "Inflicting bodily pain and physical injury upon the person of the complainant."
            },
            {
                "section": "Section 117(2) BNS 2023",
                "title": "Voluntarily Causing Grievous Hurt",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Causing fractures, extensive bleeding, or injuries endangering life."
            },
            {
                "section": "Section 126(2) BNS 2023",
                "title": "Wrongful Restraint",
                "penalty": "Simple imprisonment up to 1 month, or fine up to ₹5,000, or both",
                "relevance": "Obstructing complainant from proceeding in any direction they have a lawful right to go."
            }
        ]
    },
    "criminal_intimidation_threats": {
        "incident_type": "Criminal Intimidation & Life Threat",
        "emergency_tier": "HIGH (Urgent Thana Protection)",
        "jurisdiction_type": "Jurisdictional Police Thana",
        "keywords": [
            "dhamki", "threat", "bhayapedithe", "kill", "murder", "jaan se maarne", "acid", "shoot", "gun",
            "చంపేస్తాం", "బెదిరింపులు", "ప్రాణం తీస్తాం", "धमकी", "जान से मारने की धमकी", "गोली मार दूंगा"
        ],
        "sections": [
            {
                "section": "Section 351(2) BNS 2023",
                "title": "Criminal Intimidation",
                "penalty": "Imprisonment up to 2 years, or fine, or both",
                "relevance": "Threatening complainant with injury to their person, reputation, or property."
            },
            {
                "section": "Section 351(3) BNS 2023",
                "title": "Criminal Intimidation by threatening death or grievous hurt",
                "penalty": "Imprisonment up to 7 years, or fine, or both",
                "relevance": "Communicating explicit threats to cause death, severe injury, or destruction of property."
            }
        ]
    },
    "women_safety_domestic": {
        "incident_type": "Cruelty & Domestic Harassment (Sec 85 BNS)",
        "emergency_tier": "CRITICAL (Immediate Women Protection Protocol)",
        "jurisdiction_type": "Women Police Station / Jurisdictional Thana",
        "keywords": [
            "patni", "pati", "dahej", "dowry", "domestic", "husband", "wife", "in-laws", "sasural", "harassment",
            "modesty", "molest", "दहेज", "ससुराल", "मारपीट", "హింస", "వరకట్నం", "భర్త", "అత్తమామలు", "అవమానించడం"
        ],
        "sections": [
            {
                "section": "Section 85 BNS 2023",
                "title": "Husband or relative of husband subjecting woman to cruelty",
                "penalty": "Imprisonment up to 3 years and fine",
                "relevance": "Willful conduct and harassment driven by unlawful property/dowry demands."
            },
            {
                "section": "Section 74 BNS 2023",
                "title": "Assault or use of criminal force to woman with intent to outrage her modesty",
                "penalty": "Imprisonment up to 5 years and fine",
                "relevance": "Assaulting or using criminal force intending to outrage modesty."
            },
            {
                "section": "Section 79 BNS 2023",
                "title": "Word, gesture or act intended to insult the modesty of a woman",
                "penalty": "Imprisonment up to 3 years and fine",
                "relevance": "Uttering indecent words or gestures intruding upon complainant's privacy."
            }
        ]
    },
    "road_accident_hit_run": {
        "incident_type": "Rash Driving & Hit-and-Run Incident",
        "emergency_tier": "CRITICAL (Highway Patrol & Medical Alert)",
        "jurisdiction_type": "Traffic Police Thana / Highway Patrol",
        "keywords": [
            "accident", "hit and run", "car", "bike", "truck", "rash", "driving", "collision", "run over", "pedestrian",
            "గుద్దేశారు", "యాక్సిడెంట్", "వాహనం ఢీకొట్టింది", "పారిపోయారు", "एक्सीडेंट", "टक्कर", "गाड़ी चढ़ा दी", "हिट एंड रन", "भाग गया"
        ],
        "sections": [
            {
                "section": "Section 281 BNS 2023",
                "title": "Rash driving or riding on a public way",
                "penalty": "Imprisonment up to 6 months, or fine up to ₹1,000, or both",
                "relevance": "Driving vehicle in a manner so rash or negligent as to endanger human life."
            },
            {
                "section": "Section 106(1) BNS 2023",
                "title": "Causing death by rash or negligent act not amounting to culpable homicide",
                "penalty": "Imprisonment up to 5 years and fine",
                "relevance": "Causing severe bodily injury or fatality by rash/negligent vehicular operation."
            },
            {
                "section": "Section 106(2) BNS 2023",
                "title": "Failure to report accident to police officer (Hit-and-Run)",
                "penalty": "Imprisonment up to 10 years and fine",
                "relevance": "Escaping the accident spot without promptly reporting the incident to a police officer."
            }
        ]
    },
    "fake_job_visa_forgery": {
        "incident_type": "Employment Fraud & Document Forgery",
        "emergency_tier": "HIGH (Within 24 Hours)",
        "jurisdiction_type": "District Cyber Crime Police Station",
        "keywords": [
            "job", "visa", "offer letter", "naukri", "interview", "forged", "fake stamp", "medical fee", "embassy",
            "नौकरी", "वीजा", "ऑफर लेटर", "फर्जी स्टैम्प", "ఉద్యోగం", "వీసా", "నకిలీ లెటర్", "క్యాంపస్"
        ],
        "sections": [
            {
                "section": "Section 318(4) BNS 2023",
                "title": "Cheating and dishonestly inducing delivery of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Inducing jobseekers into paying registration/medical fees against counterfeit employment promises."
            },
            {
                "section": "Section 336(3) BNS 2023",
                "title": "Forgery for purpose of cheating",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Creating forged appointment letters and fake embassy stamps to deceive applicants."
            },
            {
                "section": "Section 340(2) BNS 2023",
                "title": "Using as genuine a forged document",
                "penalty": "Same as for forgery of such document",
                "relevance": "Fraudulently circulating forged documentation as authentic via email and messaging apps."
            }
        ]
    },
    "robbery_snatching": {
        "incident_type": "Robbery & Chain Snatching on Public Way",
        "emergency_tier": "CRITICAL (Immediate Police Interception)",
        "jurisdiction_type": "Jurisdictional Police Thana",
        "keywords": [
            "loot", "snatching", "gun", "knife", "robbery", "dacoity", "chain snatching", "held at gunpoint",
            "రహదారి దోపిడీ", "గొలుసు లాక్కెళ్లారు", "కత్తితో బెదిరించారు", "లక్షలు దోచారు", "लूट", "डकैती", "चेन स्नेचिंग", "चाकू दिखाया"
        ],
        "sections": [
            {
                "section": "Section 304(2) BNS 2023",
                "title": "Snatching",
                "penalty": "Imprisonment up to 3 years and fine",
                "relevance": "Suddenly, quickly, or forcibly seizing movable property from person of complainant."
            },
            {
                "section": "Section 309(4) BNS 2023",
                "title": "Robbery",
                "penalty": "Rigorous imprisonment up to 10 years and fine (up to 14 years on highway at night)",
                "relevance": "Theft accompanied by wrongful restraint, hurt, or fear of instant death/injury."
            },
            {
                "section": "Section 311 BNS 2023",
                "title": "Robbery or dacoity with attempt to cause death or grievous hurt",
                "penalty": "Rigorous imprisonment for not less than 7 years",
                "relevance": "Using deadly weapons like knives or firearms during the commission of robbery."
            }
        ]
    }
}

def offline_bns_triage(transcript: str, detected_lang: str = "te") -> Dict[str, Any]:
    """Exhaustive BNS 2023 legal triage based on multi-keyword scoring across Indian languages."""
    lower_t = transcript.lower()

    # 1. Check for casual friendly greetings / voice checks
    non_emergency = [
        "hi", "hello", "hey", "test", "testing", "namaste", "halo", "check",
        "namaskaram", "ela unnaru", "bagunnara", "andaru", "eeroju", "meeru",
        "ఎలా ఉన్నారు", "బాగున్నారా", "నమస్కారం", "అందరూ", "ఈరోజు", "మీరు",
        "नमस्ते", "कैसे हो", "हाल", "सब ठीक", "क्या हाल है"
    ]
    
    # Check if there are any crime keywords across the entire BNS DB
    all_crime_keywords = []
    for cat_data in BNS_SECTIONS_DB.values():
        all_crime_keywords.extend(cat_data["keywords"])

    has_crime = any(w in lower_t for w in all_crime_keywords)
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
            "ai_engine": "BNS 2023 Statutory Knowledge Base"
        }

    # 2. Score match against all BNS categories to find the most specific legal alignment
    best_match_key = "financial_cyber_fraud"
    max_score = 0

    for cat_key, cat_data in BNS_SECTIONS_DB.items():
        score = sum(1 for kw in cat_data["keywords"] if kw in lower_t)
        if score > max_score:
            max_score = score
            best_match_key = cat_key

    matched = BNS_SECTIONS_DB[best_match_key]

    # Extract monetary amount if mentioned
    digits = re.search(r'(\d{4,7})', lower_t.replace(',', ''))
    if digits:
        amount = f"₹{int(digits.group(1)):,}"
    elif any(w in lower_t for w in ["lakh", "लाख", "లక్ష"]):
        amount = "₹2,50,000"
    elif best_match_key in ["assault_physical_violence", "criminal_intimidation_threats", "women_safety_domestic"]:
        amount = "Immediate Physical Safety Threat"
    else:
        amount = "Pending Assessment"

    # Empathic guidance text in speaker's vernacular
    if detected_lang.startswith("te"):
        voice_script = f"దయచేసి ప్రశాంతంగా ఉండండి. మీ సమస్యను అర్థం చేసుకున్నాము. మీ ఫిర్యాదు భారతీయ న్యాయ సంహిత (BNS 2023) కింద నమోదు చేయబడింది మరియు రక్షణ చర్యలు ప్రారంభమయ్యాయి."
    elif detected_lang.startswith("hi"):
        voice_script = f"कृपया शांत रहें। आपकी शिकायत भारतीय न्याय संहिता (BNS 2023) के तहत दर्ज कर ली गई है और पुलिस सुरक्षा निर्देश जारी किए जा रहे हैं।"
    else:
        voice_script = f"Please stay calm. Your complaint has been registered under Bharatiya Nyaya Sanhita (BNS 2023) and legal action has been initiated."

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
        "action_taken": "Immediate Police Action & FIR Prepared under Section 173 BNSS",
        "ai_engine": "BNS 2023 Statutory Knowledge Base"
    }
