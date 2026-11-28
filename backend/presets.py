"""Official Preset Telephonic Distress Cases for Quick Testing."""

PRESET_CASES = {
    "case1_digital_arrest": {
        "title": "Digital Arrest Cyber Scam (Hinglish / 8kHz Telephonic Audio)",
        "language": "hi",
        "audio_description": "Panicked Tier-2 victim calling with heavy street background noise, auto-rickshaw horn, and phone static.",
        "transcript_codemix": "सर प्लीज हेल्प करिए! मुझे सुबह 10 बजे एक कॉल आया... वो बोल रहे थे कि वो CBI और Mumbai Police से बात कर रहे हैं। उन्होंने स्काइप पे वीडियो कॉल किया और बोले कि मेरे आधार कार्ड से ताइवान एक पार्सल भेजा गया है जिसमें ड्रग्स और पासपोर्ट्स हैं। उन्होंने मुझे 4 घंटे तक 'Digital Arrest' में रखा और बोला अगर जेल नहीं जाना है तो ₹85,000 सिक्यूरिटी डिपॉजिट के नाम पे ICICI अकाउंट में ट्रांसफर करो। मैंने डर के मारे पैसे भेज दिए सर! प्लीज मेरा पैसा वापस दिलवाइए!",
        "transcript_en": "Sir please help me! I received a call at 10 AM... they said they were calling from CBI and Mumbai Police. They video called me on Skype and said a parcel with drugs and passports was sent to Taiwan using my Aadhaar card. They kept me under 'Digital Arrest' for 4 hours and demanded ₹85,000 security deposit to an ICICI account to avoid immediate arrest. I transferred it in sheer panic! Please help recover my money!",
        "detected_lang": "hi-IN (Hinglish Code-mixed)",
        "snr_db": "8.4 dB (High Telephonic Noise)"
    },
    "case2_telugu_land_extortion": {
        "title": "Agrarian Land Threat & Extortion (Telugu / Farmland Noise)",
        "language": "te",
        "audio_description": "Farmer calling from rural Warangal with tractor engine sound and strong wind noise.",
        "transcript_codemix": "నమస్తే సార్, నా పేరు రామయ్య. నేను వరంగల్ జిల్లా పరకాల గ్రామం నుంచి మాట్లాడుతున్నాను. మా పొలం సర్వే నంబర్ 142 లో ఈరోజు ఉదయం కొంతమంది రౌడీలు వచ్చి ట్రాక్టర్లు అడ్డం పెట్టి బెదిరిస్తున్నారు. 'ఈ భూమిని వదిలేయకపోతే ప్రాణాలు తీస్తాం' అని గొడ్డళ్లతో భయపెడుతున్నారు. స్థానిక పోలీస్ స్టేషన్‌కి వెళ్దామంటే భయంగా ఉంది సార్. దయచేసి న్యాయ సహాయం చేసి రక్షణ కల్పించండి!",
        "transcript_en": "Namaste Sir, my name is Ramaiah. I am calling from Parkal village, Warangal district. In our field Survey No. 142, some goons arrived this morning with tractors and weapons threatening to kill us if we don't surrender the land. I am terrified to go to the police station alone. Please help provide emergency legal protection!",
        "detected_lang": "te-IN (Rural Telugu)",
        "snr_db": "11.2 dB (Wind & Machinery Noise)"
    },
    "case3_upi_phishing": {
        "title": "UPI Cashback Fraud / OTP Harvesting (English + Hindi)",
        "language": "en",
        "audio_description": "College student calling over cellular mobile connection after clicking a fake lottery refund link.",
        "transcript_codemix": "Hello officer, I just got scammed. An SMS came saying 'Congratulations ₹5,000 electricity subsidy approved, click link to accept into PhonePe'. When I clicked, it opened a fake payment gateway screen and asked for UPI PIN. The moment I entered it, ₹50,000 got debited from my State Bank account! Transaction ID is 432198765432. Please help me stop the transaction!",
        "transcript_en": "Hello officer, I just got scammed. An SMS came saying 'Congratulations ₹5,000 electricity subsidy approved, click link to accept into PhonePe'. When I clicked, it opened a fake payment gateway screen and asked for UPI PIN. The moment I entered it, ₹50,000 got debited from my State Bank account! Transaction ID is 432198765432. Please help me stop the transaction!",
        "detected_lang": "en-IN (Indian English Code-mixed)",
        "snr_db": "14.5 dB (Cellular Handset Noise)"
    },
    "case4_fake_job_visa": {
        "title": "Fake Overseas Job & Visa Fraud (Hindi + English)",
        "language": "hi",
        "audio_description": "Jobseeker calling after paying registration fee for forged appointment letter.",
        "transcript_codemix": "सर मेरे साथ बहुत बड़ा फ्रॉड हुआ है। मुझे टेलीग्राम पर कनाडा में डेटा एंट्री जॉब का ऑफर आया। उन्होंने मुझे प्रॉपर स्टैम्प्ड ऑफर लेटर भेजा और मेडिकल फीस के नाम पर ₹60,000 ले लिए। अब उनका नंबर बंद आ रहा है। प्लीज मेरी मदद करिए!",
        "transcript_en": "Sir I have been defrauded. I received an offer for a data entry job in Canada via Telegram. They sent a stamped appointment letter and took ₹60,000 for medical fees. Now their phone numbers are switched off. Please help me!",
        "detected_lang": "hi-IN (Hinglish Job Fraud)",
        "snr_db": "9.8 dB (Urban Room Acoustic)"
    },
    "case5_domestic_harassment": {
        "title": "Domestic Cruelty & Intimidation (Section 85 BNS)",
        "language": "hi",
        "audio_description": "Distressed woman calling emergency helpline regarding domestic violence and physical threats.",
        "transcript_codemix": "नमस्ते मैडम, मुझे बहुत डर लग रहा है। मेरे ससुराल वाले मुझे दहेज के लिए बहुत प्रताड़ित कर रहे हैं और कल रात उन्होंने मुझे जान से मारने की धमकी दी। मुझे अपने बच्चों की सुरक्षा के लिए तुरंत पुलिस सहायता चाहिए।",
        "transcript_en": "Hello Madam, I am terrified. My in-laws are severely harassing me for dowry and threatened my life last night. I need urgent police protection for myself and my children.",
        "detected_lang": "hi-IN (Domestic Emergency)",
        "snr_db": "6.5 dB (Low Background Noise)"
    }
}
