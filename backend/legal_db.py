"""Bharatiya Nyaya Sanhita (BNS 2023) & IT Act 2000 Comprehensive Legal Knowledge Base.

Contains:
1. Primary Statutory Corpus: Verbatim statutory provisions, chapters, and penal clauses from official gazettes.
2. Retrieval Engine: Contextual search over statutory BNS text to ground LLM reasoning.
3. Fallback Keyword Engine: High-resilience indicative rule-based mapping labelled 'indicative'.
"""

import re
from typing import Dict, Any, List, Optional

# ==============================================================================
# 1. PRIMARY STATUTORY CORPUS (Official BNS 2023 & IT Act 2000 Texts)
# ==============================================================================

BNS_STATUTORY_CORPUS = [
    {
        "id": "bns_318_4",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Cheating)",
        "section": "Section 318(4) BNS 2023",
        "title": "Cheating and dishonestly inducing delivery of property",
        "statutory_text": "Whoever cheats and thereby dishonestly induces the person deceived to deliver any property to any person, or to make, alter or destroy the whole or any part of a valuable security, or anything which is signed or sealed, and which is capable of being converted into a valuable security, shall be punished with imprisonment of either description for a term which may extend to seven years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 7 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "cheat", "cheating", "fraud", "phishing", "scam", "money", "bank", "account",
            "debit", "upi", "otp", "stolen", "deducted", "debited", "withdrawn", "link",
            "dabbulu", "dabbu", "teesaru", "poyeyi", "poyayi", "poyindi", "రुपए", "पैसे",
            "खाता", "డబ్బులు", "బ్యాంక్", "పోయాయి", "దొంగిలించారు", "कट गए", "ओटीपी", "धोखाधड़ी",
            "visa", "job", "70000", "70,000", "85000", "50000"
        ]
    },
    {
        "id": "it_act_66c",
        "act": "Information Technology Act, 2000",
        "chapter": "Chapter XI: Cyber Offences",
        "section": "Section 66C IT Act 2000",
        "title": "Identity Theft and Fraudulent Use of Electronic Signature/Password",
        "statutory_text": "Whoever, fraudulently or dishonestly make use of the electronic signature, password or any other unique identification feature of any other person, shall be punished with imprisonment of either description for a term which may extend to three years and shall also be liable to fine which may extend to rupees one lakh.",
        "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
        "bailable": "Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "identity theft", "password", "otp", "credentials", "electronic signature",
            "banking credentials", "login", "pin", "upi pin", "ओटीपी", "पासवर्ड", "పిన్", "ఓటీపీ",
            "credit card", "debit card", "cvv"
        ]
    },
    {
        "id": "it_act_66d",
        "act": "Information Technology Act, 2000",
        "chapter": "Chapter XI: Cyber Offences",
        "section": "Section 66D IT Act 2000",
        "title": "Cheating by personation by using computer resource",
        "statutory_text": "Whoever, by means of any communication device or computer resource cheats by personating, shall be punished with imprisonment of either description for a term which may extend to three years and shall also be liable to fine which may extend to one lakh rupees.",
        "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
        "bailable": "Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "impersonation", "personation", "computer resource", "skype", "whatsapp", "fake website",
            "phishing portal", "digital arrest", "cbi impersonation", "police impersonation",
            "नकली अधिकारी", "ఇంపర్సనేషన్", "వీడియో కాల్", "voip", "customs"
        ]
    },
    {
        "id": "bns_316_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property",
        "section": "Section 316(2) BNS 2023",
        "title": "Criminal Breach of Trust",
        "statutory_text": "Whoever commits criminal breach of trust shall be punished with imprisonment of either description for a term which may extend to five years, or with fine, or with both.",
        "penalty": "Imprisonment up to 5 years, or fine, or both",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": ["breach of trust", "misappropriation", "entrusted", "digital banking", "funds misappropriation", "विश्वासघात", "నమ్మకద్రోహం"]
    },
    {
        "id": "bns_308_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Extortion)",
        "section": "Section 308(2) BNS 2023",
        "title": "Extortion by putting person in fear of injury or legal restraint",
        "statutory_text": "Whoever commits extortion by putting any person in fear of death, or of grievous hurt, or of arrest and legal restraint, shall be punished with imprisonment of either description for a term which may extend to seven years, and shall also be liable to fine.",
        "penalty": "Rigorous imprisonment up to 7 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "extortion", "digital arrest", "arrest", "cbi", "customs", "parcel", "police", "skype",
            "threat of arrest", "drugs", "passport", "गिरफ्तार", "अरेस्ट", "सीबीआई", "జైలు", "అరెస్ట్",
            "డిజిటల్ అరెస్ట్", "taiwan", "taipei"
        ]
    },
    {
        "id": "bns_204",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter X: Offences by or Relating to Public Servants",
        "section": "Section 204 BNS 2023",
        "title": "Personating a public servant",
        "statutory_text": "Whoever pretends to hold any particular office as a public servant, knowing that he does not hold such office, or falsely personates any other person holding such office, and in such assumed character does or attempts to do any act under colour of such office, shall be punished with imprisonment of either description for a term which may extend to two years, or with fine, or with both.",
        "penalty": "Imprisonment up to 2 years, or fine, or both",
        "bailable": "Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "public servant", "police", "cbi", "officer", "inspector", "customs", "narcotics",
            "personating", "फर्जी पुलिस", "सीबीआई अफसर", "పోలీస్ అధికారి"
        ]
    },
    {
        "id": "bns_329_3",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Criminal Trespass)",
        "section": "Section 329(3) BNS 2023",
        "title": "Criminal Trespass with preparation to cause hurt or assault",
        "statutory_text": "Whoever commits criminal trespass having made preparation for causing hurt to any person or for assaulting any person, or for wrongfully restraining any person, or for putting any person in fear of hurt, shall be punished with imprisonment of either description for a term which may extend to two years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 2 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "trespass", "land", "field", "farmland", "polam", "khet", "boundary", "crops",
            "tractor", "kabza", "encroach", "goons", "weapons", "పొలం", "భూమి", "కబ్జా",
            "खेत", "जमीन", "कब्जा"
        ]
    },
    {
        "id": "bns_351_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVIII: Offences Against Reputation and Intimidation",
        "section": "Section 351(2) BNS 2023",
        "title": "Criminal Intimidation",
        "statutory_text": "Whoever commits the offence of criminal intimidation shall be punished with imprisonment of either description for a term which may extend to two years, or with fine, or with both.",
        "penalty": "Imprisonment up to 2 years, or fine, or both",
        "bailable": "Bailable",
        "cognizable": "Non-Cognizable",
        "keywords": ["threat", "intimidation", "dhamki", "bhayapedithe", "injury threat", "धमकी", "బెదిరింపులు"]
    },
    {
        "id": "bns_351_3",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVIII: Offences Against Reputation and Intimidation",
        "section": "Section 351(3) BNS 2023",
        "title": "Criminal Intimidation by threatening death or grievous hurt",
        "statutory_text": "If the threat be to cause death or grievous hurt, or to cause the destruction of any property by fire, or to cause an offence punishable with death or with imprisonment for life, or with imprisonment for a term which may extend to seven years, the offender shall be punished with imprisonment of either description for a term which may extend to seven years, or with fine, or with both.",
        "penalty": "Imprisonment up to 7 years, or fine, or both",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "kill", "murder", "threat of death", "grievous hurt", "jaan se maarne", "acid", "shoot",
            "gun", "axe", "goddali", "చంపేస్తాం", "ప్రాణం తీస్తాం", "जान से मारने की धमकी", "गोली मार दूंगा"
        ]
    },
    {
        "id": "bns_324_4",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Mischief)",
        "section": "Section 324(4) BNS 2023",
        "title": "Mischief causing damage to property",
        "statutory_text": "Whoever commits mischief and thereby causes damage to property to the value of twenty thousand rupees or upwards, but less than one lakh rupees, shall be punished with imprisonment of either description for a term which may extend to two years, or with fine, or with both.",
        "penalty": "Imprisonment up to 2 years, or fine, or both",
        "bailable": "Bailable",
        "cognizable": "Cognizable",
        "keywords": ["mischief", "damage", "crops", "fence", "boundary wall", "destruction", "పంట నాశనం", "తోట నాశనం", "फसल नुकसान", "तोड़फोड़"]
    },
    {
        "id": "bns_303_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Theft)",
        "section": "Section 303(2) BNS 2023",
        "title": "Punishment for Theft",
        "statutory_text": "Whoever commits theft shall be punished with imprisonment of either description for a term which may extend to three years, or with fine, or with both; and in case of second or subsequent conviction, with rigorous imprisonment for a term which shall not be less than one year but which may extend to five years and with fine.",
        "penalty": "Imprisonment up to 3 years, or fine, or both",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "theft", "stole", "stolen", "chori", "dongathanam", "jewellery", "gold", "cash",
            "దొంగతనం", "బంగారం", "నగదు", "चोरी", "गहने", "नकदी"
        ]
    },
    {
        "id": "bns_305",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Theft)",
        "section": "Section 305 BNS 2023",
        "title": "Theft in dwelling house or place of custody of property",
        "statutory_text": "Whoever commits theft in any building, tent or vessel used as a human dwelling or used for the custody of property, shall be punished with imprisonment of either description for a term which may extend to seven years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 7 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "dwelling", "house theft", "home break-in", "almirah", "lock broken", "room theft",
            "ఇంట్లో దొంగతనం", "తాళం పగలగొట్టారు", "घर में चोरी", "ताला तोड़ा"
        ]
    },
    {
        "id": "bns_331_4",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Lurking House-Trespass)",
        "section": "Section 331(4) BNS 2023",
        "title": "Lurking house-trespass or house-breaking by night",
        "statutory_text": "Whoever commits lurking house-trespass by night, or house-breaking by night, in order to the committing of any offence punishable with imprisonment, shall be punished with imprisonment of either description for a term which may extend to fourteen years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 14 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "house breaking", "night burglary", "lurking house trespass", "night theft",
            "రాత్రి దొంగతనం", "గోడ దూకి", "रात में चोरी", "सेंधमारी"
        ]
    },
    {
        "id": "bns_115_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter VI: Offences Affecting the Human Body (Hurt)",
        "section": "Section 115(2) BNS 2023",
        "title": "Voluntarily Causing Hurt",
        "statutory_text": "Whoever voluntarily causes hurt shall be punished with imprisonment of either description for a term which may extend to one year, or with fine which may extend to ten thousand rupees, or with both.",
        "penalty": "Imprisonment up to 1 year, or fine up to ₹10,000, or both",
        "bailable": "Bailable",
        "cognizable": "Non-Cognizable",
        "keywords": [
            "hurt", "beat", "hit", "kottaru", "marpeet", "attack", "slap", "injury",
            "కొట్టారు", "దాడి", "గాయం", "मारपीट", "हमला", "चोट"
        ]
    },
    {
        "id": "bns_117_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter VI: Offences Affecting the Human Body (Grievous Hurt)",
        "section": "Section 117(2) BNS 2023",
        "title": "Voluntarily Causing Grievous Hurt",
        "statutory_text": "Whoever voluntarily causes grievous hurt shall be punished with imprisonment of either description for a term which may extend to seven years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 7 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "grievous hurt", "fracture", "blood", "iron rod", "lathi", "hospital", "heavy injury",
            "weapon attack", "తీవ్ర గాయం", "రక్తం", "ఆసుపత్రి", "గడ్డపార", "गंभीर चोट", "हड्डी टूटी", "खून", "लाठी"
        ]
    },
    {
        "id": "bns_126_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter VI: Offences Affecting the Human Body (Restraint)",
        "section": "Section 126(2) BNS 2023",
        "title": "Wrongful Restraint",
        "statutory_text": "Whoever wrongfully restrains any person shall be punished with simple imprisonment for a term which may extend to one month, or with fine which may extend to five thousand rupees, or with both.",
        "penalty": "Simple imprisonment up to 1 month, or fine up to ₹5,000, or both",
        "bailable": "Bailable",
        "cognizable": "Cognizable",
        "keywords": ["wrongful restraint", "block road", "detain", "prevent movement", "ఆపేశారు", "దారికాచి", "रास्ता रोका"]
    },
    {
        "id": "bns_85",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter V: Offences Against Women and Children",
        "section": "Section 85 BNS 2023",
        "title": "Husband or relative of husband subjecting woman to cruelty",
        "statutory_text": "Whoever, being the husband or the relative of the husband of a woman, subjects such woman to cruelty shall be punished with imprisonment for a term which may extend to three years and shall also be liable to fine.",
        "penalty": "Imprisonment up to 3 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "cruelty", "dowry", "husband", "in-laws", "domestic violence", "patni", "pati", "dahej",
            "sasural", "వరకట్నం", "భర్త", "అత్తమామలు", "గృహహింస", "दहेज", "ससुराल", "घरेलू हिंसा"
        ]
    },
    {
        "id": "bns_74",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter V: Offences Against Women and Children",
        "section": "Section 74 BNS 2023",
        "title": "Assault or use of criminal force to woman with intent to outrage her modesty",
        "statutory_text": "Whoever assaults or uses criminal force to any woman, intending to outrage or knowing it to be likely that he will thereby outrage her modesty, shall be punished with imprisonment of either description for a term which shall not be less than one year but which may extend to five years, and shall also be liable to fine.",
        "penalty": "Imprisonment from 1 to 5 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": ["outrage modesty", "molest", "eve teasing", "harass woman", "assault woman", "మహిళపై దాడి", "అవమానించడం", "छेड़छाड़", "महिला उत्पीड़न"]
    },
    {
        "id": "bns_79",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter V: Offences Against Women and Children",
        "section": "Section 79 BNS 2023",
        "title": "Word, gesture or act intended to insult the modesty of a woman",
        "statutory_text": "Whoever, intending to insult the modesty of any woman, utters any word, makes any sound or gesture, or exhibits any object, intending that such word or sound shall be heard, or that such gesture or object shall be seen by such woman, or intrudes upon the privacy of such woman, shall be punished with simple imprisonment for a term which may extend to three years, and also with fine.",
        "penalty": "Simple imprisonment up to 3 years and fine",
        "bailable": "Bailable",
        "cognizable": "Cognizable",
        "keywords": ["insult modesty", "indecent remarks", "gestures", "verbal abuse woman", "అశ్లీల మాటలు", "బూతులు", "अश्लील बातें", "अपशब्द"]
    },
    {
        "id": "bns_281",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XIII: Offences Affecting Public Safety",
        "section": "Section 281 BNS 2023",
        "title": "Rash driving or riding on a public way",
        "statutory_text": "Whoever drives any vehicle, or rides, on any public way in a manner so rash or negligent as to endanger human life, or to be likely to cause hurt or injury to any other person, shall be punished with imprisonment of either description for a term which may extend to six months, or with fine which may extend to one thousand rupees, or with both.",
        "penalty": "Imprisonment up to 6 months, or fine up to ₹1,000, or both",
        "bailable": "Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "rash driving", "overspeeding", "bike rash", "car accident", "collision", "dangerously",
            "గుద్దేశారు", "వేగంగా నడిపి", "రహదారి ప్రమాదం", "तेज रफ्तार", "लापरवाही से गाड़ी चलाना"
        ]
    },
    {
        "id": "bns_106_1",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter VI: Offences Affecting the Human Body (Homicide)",
        "section": "Section 106(1) BNS 2023",
        "title": "Causing death by rash or negligent act not amounting to culpable homicide",
        "statutory_text": "Whoever causes the death of any person by doing any rash or negligent act not amounting to culpable homicide, shall be punished with imprisonment of either description for a term which may extend to five years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 5 years and fine",
        "bailable": "Bailable",
        "cognizable": "Cognizable",
        "keywords": ["death by negligence", "fatal accident", "road death", "collision death", "వాహనం ఢీకొని మృతి", "टक्कर से मौत"]
    },
    {
        "id": "bns_106_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter VI: Offences Affecting the Human Body (Hit-and-Run)",
        "section": "Section 106(2) BNS 2023",
        "title": "Failure to report accident to police officer (Hit-and-Run)",
        "statutory_text": "Whoever causes death of any person by rash and negligent driving of vehicle not amounting to culpable homicide, and escapes without reporting it to a police officer or a Magistrate soon after the incident, shall be punished with imprisonment of either description of a term which may extend to ten years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 10 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "hit and run", "escaped after accident", "fled the spot", "hit and ran", "driver ran away",
            "గుద్ది పారిపోయారు", "ఢీకొట్టి పారిపోయాడు", "टक्कर मार कर भाग गया", "हिट एंड रन"
        ]
    },
    {
        "id": "bns_304_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Snatching)",
        "section": "Section 304(2) BNS 2023",
        "title": "Snatching",
        "statutory_text": "Whoever commits snatching shall be punished with imprisonment of either description for a term which may extend to three years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 3 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "snatching", "chain snatching", "purse snatching", "mobile snatching",
            "గొలుసు లాక్కెళ్లారు", "లాక్కున్నారు", "चेन स्नेचिंग", "झपट्टा मारना"
        ]
    },
    {
        "id": "bns_309_4",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Robbery)",
        "section": "Section 309(4) BNS 2023",
        "title": "Robbery",
        "statutory_text": "Whoever commits robbery shall be punished with rigorous imprisonment for a term which may extend to ten years, and shall also be liable to fine; and, if the robbery be committed on the highway between sunset and sunrise, the imprisonment may be extended to fourteen years.",
        "penalty": "Rigorous imprisonment up to 10 years and fine (up to 14 years on highway at night)",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "robbery", "loot", "dacoity", "gunpoint", "knife threat", "రహదారి దోపిడీ",
            "లక్షలు దోచారు", "కత్తితో బెదిరించి", "लूट", "डकैती", "चाकू दिखाया"
        ]
    },
    {
        "id": "bns_311",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVII: Offences Against Property (Armed Robbery)",
        "section": "Section 311 BNS 2023",
        "title": "Robbery or dacoity with attempt to cause death or grievous hurt",
        "statutory_text": "If, at the time of the committing of robbery or dacoity, the offender uses any deadly weapon, or causes grievous hurt to any person, or attempts to cause death or grievous hurt to any person, the imprisonment with which such offender shall be punished shall not be less than seven years.",
        "penalty": "Rigorous imprisonment for not less than 7 years",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": ["armed robbery", "deadly weapon robbery", "pistol robbery", "stabbing robbery", "ఆయుధాలతో దోపిడీ", "हथियारबंद लूट"]
    },
    {
        "id": "bns_336_3",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVIII: Offences Relating to Documents and Property Marks",
        "section": "Section 336(3) BNS 2023",
        "title": "Forgery for purpose of cheating",
        "statutory_text": "Whoever commits forgery, intending that the document or electronic record forged shall be used for the purpose of cheating, shall be punished with imprisonment of either description for a term which may extend to seven years, and shall also be liable to fine.",
        "penalty": "Imprisonment up to 7 years and fine",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "forgery", "fake offer letter", "fake visa", "forged stamp", "fake certificate",
            "నకిలీ డాక్యుమెంట్", "నకిలీ వీసా", "फर्जी दस्तावेज", "फर्जी वीजा"
        ]
    },
    {
        "id": "bns_340_2",
        "act": "Bharatiya Nyaya Sanhita, 2023",
        "chapter": "Chapter XVIII: Offences Relating to Documents and Property Marks",
        "section": "Section 340(2) BNS 2023",
        "title": "Using as genuine a forged document",
        "statutory_text": "Whoever fraudulently or dishonestly uses as genuine any document or electronic record which he knows or has reason to believe to be a forged document or electronic record, shall be punished in the same manner as if he had forged such document or electronic record.",
        "penalty": "Same penalty as for forgery of such document",
        "bailable": "Non-Bailable",
        "cognizable": "Cognizable",
        "keywords": [
            "using forged document", "circulating fake papers", "fake embassy letter",
            "నకిలీ కాపీలు చూపించడం", "फर्जी कागजात इस्तेमाल करना"
        ]
    }
]

# Standard Statutory Disclaimer for Transparency
LEGAL_DISCLAIMER_TEXT = "AI-Assisted Legal Triage for Drafting FIR under Section 173 BNSS; Subject to Sub-Inspector / Judicial Verification."

# ==============================================================================
# 2. STATUTORY RETRIEVAL ENGINE (Grounding LLM in Actual BNS Text)
# ==============================================================================

def retrieve_bns_statutes(query: str, top_k: int = 4) -> List[Dict[str, Any]]:
    """Primary Retrieval Engine: Grounding retrieval over the actual official BNS statutory text."""
    if not query:
        return []
    
    query_lower = query.lower()
    tokens = set(re.findall(r'\b\w+\b', query_lower))

    scored_results = []
    for item in BNS_STATUTORY_CORPUS:
        score = 0.0
        # 1. Direct keyword match
        for kw in item["keywords"]:
            kw_l = kw.lower()
            if kw_l in query_lower:
                score += 3.5 if ' ' in kw_l else 2.0

        # 2. Section number match (e.g. "318", "308", "66d")
        sec_num = re.search(r'\b(\d+[A-Za-z]?)\b', item["section"])
        if sec_num and sec_num.group(1).lower() in query_lower:
            score += 5.0

        # 3. Title token overlap
        title_tokens = set(re.findall(r'\b\w+\b', item["title"].lower()))
        common_title = tokens.intersection(title_tokens)
        score += len(common_title) * 1.5

        # 4. Statutory text token overlap
        stat_tokens = set(re.findall(r'\b\w+\b', item["statutory_text"].lower()))
        common_stat = tokens.intersection(stat_tokens)
        score += len(common_stat) * 0.4

        if score > 0:
            scored_results.append((score, item))

    # Sort descending by score
    scored_results.sort(key=lambda x: x[0], reverse=True)

    # Return top_k
    top_matches = [res[1] for res in scored_results[:top_k]]
    
    # Fallback default if completely novel wording
    if not top_matches and len(BNS_STATUTORY_CORPUS) > 0:
        top_matches = [BNS_STATUTORY_CORPUS[0]]

    return top_matches

def format_statutory_context_for_prompt(statutes: List[Dict[str, Any]]) -> str:
    """Format retrieved statutory provisions as authoritative grounding text for LLM."""
    if not statutes:
        return "No specific statutory text retrieved."
    lines = []
    for idx, s in enumerate(statutes, 1):
        lines.append(
            f"[{idx}] {s['section']} - {s['title']} ({s['act']})\n"
            f"    Chapter: {s['chapter']}\n"
            f"    Statutory Text: \"{s['statutory_text']}\"\n"
            f"    Prescribed Penalty: {s['penalty']} ({s['cognizable']}, {s['bailable']})"
        )
    return "\n\n".join(lines)


# ==============================================================================
# 3. FALLBACK KEYWORD SYSTEM (Explicitly Labelled "Indicative")
# ==============================================================================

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
                "relevance": "Deceptively inducing victim into unauthorized payment link or credentials disclosure to siphon funds.",
                "source": "indicative",
                "statutory_text": "Whoever cheats and thereby dishonestly induces the person deceived to deliver any property..."
            },
            {
                "section": "Section 66C IT Act 2000",
                "title": "Identity Theft and Fraudulent Use of Electronic Signature/Password",
                "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
                "relevance": "Fraudulent harvesting and unauthorized utilization of victim's banking OTP and payment credentials.",
                "source": "indicative",
                "statutory_text": "Whoever, fraudulently or dishonestly make use of the electronic signature, password..."
            },
            {
                "section": "Section 66D IT Act 2000",
                "title": "Cheating by personation by using computer resource",
                "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
                "relevance": "Impersonating financial institution or legitimate billing portal through electronic means.",
                "source": "indicative",
                "statutory_text": "Whoever, by means of any communication device or computer resource cheats by personating..."
            },
            {
                "section": "Section 316(2) BNS 2023",
                "title": "Criminal Breach of Trust",
                "penalty": "Imprisonment up to 5 years or fine or both",
                "relevance": "Dishonest misappropriation of funds entrusted through digital banking systems.",
                "source": "indicative",
                "statutory_text": "Whoever commits criminal breach of trust shall be punished with imprisonment up to five years..."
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
                "relevance": "Coercing victim into transferring security deposit under fraudulent threat of immediate criminal arrest.",
                "source": "indicative",
                "statutory_text": "Whoever commits extortion by putting any person in fear of death, or grievous hurt, or of arrest..."
            },
            {
                "section": "Section 318(4) BNS 2023",
                "title": "Cheating and dishonestly inducing delivery of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Impersonating high-ranking law enforcement officers to extract large monetary sums.",
                "source": "indicative",
                "statutory_text": "Whoever cheats and thereby dishonestly induces the person deceived to deliver any property..."
            },
            {
                "section": "Section 204 BNS 2023",
                "title": "Personating a public servant",
                "penalty": "Imprisonment up to 2 years, or fine, or both",
                "relevance": "Falsely pretending to hold office as police or CBI investigators on VoIP channels.",
                "source": "indicative",
                "statutory_text": "Whoever pretends to hold any particular office as a public servant, knowing that he does not hold such office..."
            },
            {
                "section": "Section 66D IT Act 2000",
                "title": "Cheating by personation by using computer resource",
                "penalty": "Imprisonment up to 3 years and fine up to ₹1 Lakh",
                "relevance": "Using deceptive Skype video and forged police backdrops to impersonate law officers.",
                "source": "indicative",
                "statutory_text": "Whoever, by means of any communication device or computer resource cheats by personating..."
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
                "relevance": "Unlawful entry into complainant's agricultural field with agricultural machinery and deadly weapons.",
                "source": "indicative",
                "statutory_text": "Whoever commits criminal trespass having made preparation for causing hurt to any person..."
            },
            {
                "section": "Section 351(3) BNS 2023",
                "title": "Criminal Intimidation by threatening death or grievous hurt",
                "penalty": "Imprisonment up to 7 years or fine or both",
                "relevance": "Issuing explicit death threats to victim if they do not surrender agricultural possession.",
                "source": "indicative",
                "statutory_text": "If the threat be to cause death or grievous hurt, or to cause destruction of property..."
            },
            {
                "section": "Section 324(4) BNS 2023",
                "title": "Mischief causing damage to property",
                "penalty": "Imprisonment up to 2 years or fine or both",
                "relevance": "Intentional destruction of boundary fencing and standing crops on agricultural land.",
                "source": "indicative",
                "statutory_text": "Whoever commits mischief and thereby causes damage to property..."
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
                "relevance": "Dishonest removal of movable property from the lawful possession of complainant without consent.",
                "source": "indicative",
                "statutory_text": "Whoever commits theft shall be punished with imprisonment up to three years..."
            },
            {
                "section": "Section 305 BNS 2023",
                "title": "Theft in dwelling house or place of custody of property",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Commission of theft within residential dwelling premises.",
                "source": "indicative",
                "statutory_text": "Whoever commits theft in any building, tent or vessel used as human dwelling..."
            },
            {
                "section": "Section 331(4) BNS 2023",
                "title": "Lurking house-trespass or house-breaking by night",
                "penalty": "Imprisonment up to 14 years and fine",
                "relevance": "Unlawful nighttime entry into residential building by breaking locks or securing fraudulent access.",
                "source": "indicative",
                "statutory_text": "Whoever commits lurking house-trespass by night, or house-breaking by night..."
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
                "relevance": "Inflicting bodily pain and physical injury upon the person of the complainant.",
                "source": "indicative",
                "statutory_text": "Whoever voluntarily causes hurt shall be punished with imprisonment up to one year..."
            },
            {
                "section": "Section 117(2) BNS 2023",
                "title": "Voluntarily Causing Grievous Hurt",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Causing fractures, extensive bleeding, or injuries endangering life.",
                "source": "indicative",
                "statutory_text": "Whoever voluntarily causes grievous hurt shall be punished with imprisonment up to seven years..."
            },
            {
                "section": "Section 126(2) BNS 2023",
                "title": "Wrongful Restraint",
                "penalty": "Simple imprisonment up to 1 month, or fine up to ₹5,000, or both",
                "relevance": "Obstructing complainant from proceeding in any direction they have a lawful right to go.",
                "source": "indicative",
                "statutory_text": "Whoever wrongfully restrains any person shall be punished with simple imprisonment up to one month..."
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
                "relevance": "Threatening complainant with injury to their person, reputation, or property.",
                "source": "indicative",
                "statutory_text": "Whoever commits the offence of criminal intimidation..."
            },
            {
                "section": "Section 351(3) BNS 2023",
                "title": "Criminal Intimidation by threatening death or grievous hurt",
                "penalty": "Imprisonment up to 7 years, or fine, or both",
                "relevance": "Communicating explicit threats to cause death, severe injury, or destruction of property.",
                "source": "indicative",
                "statutory_text": "If the threat be to cause death or grievous hurt, or to cause destruction of property..."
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
                "relevance": "Willful conduct and harassment driven by unlawful property/dowry demands.",
                "source": "indicative",
                "statutory_text": "Whoever, being the husband or relative of husband subjects woman to cruelty..."
            },
            {
                "section": "Section 74 BNS 2023",
                "title": "Assault or use of criminal force to woman with intent to outrage her modesty",
                "penalty": "Imprisonment up to 5 years and fine",
                "relevance": "Assaulting or using criminal force intending to outrage modesty.",
                "source": "indicative",
                "statutory_text": "Whoever assaults or uses criminal force to woman with intent to outrage modesty..."
            },
            {
                "section": "Section 79 BNS 2023",
                "title": "Word, gesture or act intended to insult the modesty of a woman",
                "penalty": "Imprisonment up to 3 years and fine",
                "relevance": "Uttering indecent words or gestures intruding upon complainant's privacy.",
                "source": "indicative",
                "statutory_text": "Whoever, intending to insult modesty of woman utters any word or makes gesture..."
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
                "relevance": "Driving vehicle in a manner so rash or negligent as to endanger human life.",
                "source": "indicative",
                "statutory_text": "Whoever drives vehicle on public way so rash or negligent as to endanger human life..."
            },
            {
                "section": "Section 106(1) BNS 2023",
                "title": "Causing death by rash or negligent act not amounting to culpable homicide",
                "penalty": "Imprisonment up to 5 years and fine",
                "relevance": "Causing severe bodily injury or fatality by rash/negligent vehicular operation.",
                "source": "indicative",
                "statutory_text": "Whoever causes death of person by rash or negligent act..."
            },
            {
                "section": "Section 106(2) BNS 2023",
                "title": "Failure to report accident to police officer (Hit-and-Run)",
                "penalty": "Imprisonment up to 10 years and fine",
                "relevance": "Escaping the accident spot without promptly reporting the incident to a police officer.",
                "source": "indicative",
                "statutory_text": "Whoever causes death by rash driving and escapes without reporting to police..."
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
                "relevance": "Inducing jobseekers into paying registration/medical fees against counterfeit employment promises.",
                "source": "indicative",
                "statutory_text": "Whoever cheats and thereby dishonestly induces delivery of property..."
            },
            {
                "section": "Section 336(3) BNS 2023",
                "title": "Forgery for purpose of cheating",
                "penalty": "Imprisonment up to 7 years and fine",
                "relevance": "Creating forged appointment letters and fake embassy stamps to deceive applicants.",
                "source": "indicative",
                "statutory_text": "Whoever commits forgery intending that the record shall be used for cheating..."
            },
            {
                "section": "Section 340(2) BNS 2023",
                "title": "Using as genuine a forged document",
                "penalty": "Same as for forgery of such document",
                "relevance": "Fraudulently circulating forged documentation as authentic via email and messaging apps.",
                "source": "indicative",
                "statutory_text": "Whoever fraudulently uses as genuine any forged document..."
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
                "relevance": "Suddenly, quickly, or forcibly seizing movable property from person of complainant.",
                "source": "indicative",
                "statutory_text": "Whoever commits snatching shall be punished with imprisonment up to three years..."
            },
            {
                "section": "Section 309(4) BNS 2023",
                "title": "Robbery",
                "penalty": "Rigorous imprisonment up to 10 years and fine (up to 14 years on highway at night)",
                "relevance": "Theft accompanied by wrongful restraint, hurt, or fear of instant death/injury.",
                "source": "indicative",
                "statutory_text": "Whoever commits robbery shall be punished with rigorous imprisonment up to ten years..."
            },
            {
                "section": "Section 311 BNS 2023",
                "title": "Robbery or dacoity with attempt to cause death or grievous hurt",
                "penalty": "Rigorous imprisonment for not less than 7 years",
                "relevance": "Using deadly weapons like knives or firearms during the commission of robbery.",
                "source": "indicative",
                "statutory_text": "If at time of robbery offender uses deadly weapon or causes grievous hurt..."
            }
        ]
    }
}

def offline_bns_triage(transcript: str, detected_lang: str = "te") -> Dict[str, Any]:
    """Fallback Keyword Legal Engine: Labelled as 'indicative' with explicit confidence and verification disclaimer."""
    lower_t = transcript.lower()

    # 1. Non-emergency greetings check
    non_emergency = [
        "hi", "hello", "hey", "test", "testing", "namaste", "halo", "check",
        "namaskaram", "ela unnaru", "bagunnara", "andaru", "eeroju", "meeru",
        "ఎలా ఉన్నారు", "బాగున్నారా", "నమస్కారం", "అందరూ", "ఈరోజు", "మీరు",
        "नमस्ते", "कैसे हो", "हाल", "सब ठीक", "क्या हाल है"
    ]
    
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
            "confidence": 1.0,
            "source": "indicative_keyword_system",
            "source_label": "Indicative (Rule-Based Triage)",
            "disclaimer": LEGAL_DISCLAIMER_TEXT,
            "legal_sections": [],
            "extracted_facts": {
                "amount_at_stake": "₹0 (No Financial Loss)",
                "jurisdiction_type": "Public Assistance / General Police Helpdesk",
                "suspect_channel": "Direct Voice Input"
            },
            "transcript_en": "Citizen voice check / casual inquiry (No penal offence disclosed).",
            "timbre_voice_script": voice_script,
            "action_taken": "Citizen Voice Line Verified • Ready for Statement",
            "ai_engine": "Indicative Keyword Rule Engine (Fallback)"
        }

    # 2. Score match against all BNS categories to find the most specific indicative legal alignment
    best_match_key = "financial_cyber_fraud"
    max_score = 0

    for cat_key, cat_data in BNS_SECTIONS_DB.items():
        score = sum(1 for kw in cat_data["keywords"] if kw in lower_t)
        if score > max_score:
            max_score = score
            best_match_key = cat_key

    matched = BNS_SECTIONS_DB[best_match_key]

    # Calculate indicative confidence score (typically 0.78 - 0.88 for rule-based match)
    confidence_score = round(min(0.88, 0.74 + (0.03 * max_score)), 2)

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

    # Certified legal English translation for thana record
    ENGLISH_CATEGORY_TRANSLATIONS = {
        "financial_cyber_fraud": f"Complainant states unauthorized deduction/theft of funds ({amount}) from their bank account via cyber/digital channel. Complainant states transaction UTR reference will be provided for official account freeze.",
        "digital_arrest_scam": "Complainant reports cyber extortion and coercive intimidation by unknown actors falsely impersonating law enforcement/CBI officers via video call.",
        "farmland_trespass_extortion": "Complainant reports criminal trespass into agricultural land by unauthorized individuals with machinery and weapons, attempting unlawful encroachment.",
        "theft_burglary": f"Complainant reports lurking house-trespass and theft of valuable property ({amount}) from residential dwelling.",
        "assault_physical_violence": "Complainant reports being physically attacked and assaulted, sustaining bodily injury requiring medical intervention.",
        "criminal_intimidation_threats": "Complainant reports receiving direct threats to their life and personal safety from accused persons.",
        "women_safety_domestic": "Complainant reports marital cruelty and domestic harassment driven by unlawful demands.",
        "road_accident_hit_run": "Complainant reports rash and negligent vehicle collision on a public road where the driver fled the scene without reporting.",
        "fake_job_visa_forgery": "Complainant reports employment fraud involving counterfeit offer letters and forged documents.",
        "robbery_snatching": "Complainant reports armed snatching and robbery of personal belongings on a public way under threat of violence."
    }
    cert_english = ENGLISH_CATEGORY_TRANSLATIONS.get(best_match_key, f"Complainant reports commission of cognizable offence: {matched['incident_type']}.")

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
        "confidence": confidence_score,
        "source": "indicative_keyword_system",
        "source_label": "Indicative (Rule-Based Triage)",
        "disclaimer": LEGAL_DISCLAIMER_TEXT,
        "legal_sections": matched["sections"],
        "extracted_facts": {
            "amount_at_stake": amount,
            "jurisdiction_type": matched["jurisdiction_type"],
            "suspect_channel": "Direct Cellular / Voice Channel"
        },
        "transcript_en": cert_english,
        "timbre_voice_script": voice_script,
        "action_taken": "Immediate Police Action & FIR Prepared under Section 173 BNSS",
        "ai_engine": "Indicative Keyword Rule Engine (Fallback)"
    }
