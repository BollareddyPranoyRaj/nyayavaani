# ⚖️ NyayaVaani (న్యాయవాణి / न्यायवाणी)
### AI Vernacular Telephonic Legal First-Responder & Xerox-Ready FIR Generator for Bharat

> **Developer:** Bollareddy Pranoy Raj  
> 🌐 **Live Web Application:** [https://nyayavaani-mify.onrender.com](https://nyayavaani-mify.onrender.com)  
> 📄 **Official Standards:** CCTNS FORM - IF1 (Integrated Form) under Section 173 BNSS (2023) & BNS (2023)

[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688.svg?style=flat&logo=fastapi)](https://fastapi.tiangolo.com)
[![Google Gemini](https://img.shields.io/badge/LLM-Google%20Gemini%202.5%20Flash-4285F4?logo=google)](https://ai.google.dev)
[![Legal Framework](https://img.shields.io/badge/Legal%20Framework-BNS%20%26%20BNSS%202023-orange)](https://www.mha.gov.in)
[![FIR Format](https://img.shields.io/badge/FIR%20Format-CCTNS%20FORM--IF1-darkgreen)](https://ncrb.gov.in)
[![Languages](https://img.shields.io/badge/Languages-Telugu%20%7C%20Hindi%20%7C%20English-blue)]()
[![License](https://img.shields.io/badge/License-MIT-amber.svg)](LICENSE)

---

## 🎯 The Problem We Solve
In India, over **90% of rural and Tier-2/3 citizens** face severe hurdles when reporting crimes, extortion, or cyber frauds (such as *Digital Arrest*, *UPI refund scams*, or *farmland extortion*):
1. **The Language & Drafting Barrier:** Citizens speak in regional mother tongues (Telugu, Hindi, rural dialects), while police FIRs and court records mandate formal legal English and accurate penal code citations.
2. **The New Penal Code Transition (BNS 2023):** With India replacing the colonial IPC with the **Bharatiya Nyaya Sanhita (BNS 2023)** and **Bharatiya Nagarik Suraksha Sanhita (BNSS 2023)**, ordinary citizens do not know the newly enacted statutory sections.
3. **Police Station (Thana) Friction:** Distressed citizens spend hours at police stations searching for someone to write their complaint. Hand-written informal letters often lack critical evidence details, resulting in delays.
4. **Preventing Prank Spam:** Automated direct telephonic dispatch can flood police control rooms with fake calls and spam. 

**The NyayaVaani Solution:** An empathetic AI first-responder that listens to the citizen's voice in **Telugu, Hindi, or English**, accurately cites the newly enacted **BNS 2023 and IT Act sections**, translates the statement into certified legal English, and instantly generates an authentic, printout-ready **FORM - IF1 First Information Report PDF**. The citizen simply prints or photocopies (Xeroxes) this document and submits it directly to the local police station for immediate verification and signature.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["📞 Citizen Telephonic Voice (Telugu / Hindi / English)"] --> B["🎙️ Web Speech Neural STT (te-IN / hi-IN / en-IN)"]
    B -->|"Spoken Vernacular Statement"| C["🧠 Google Gemini 2.5 Flash Legal Reasoner"]
    
    subgraph Legal_Core ["Legal Intelligence & Triage Engine"]
        C1["Non-Emergency vs. Crime Triage"]
        C2["Statutory Mapping (BNS 2023 & IT Act 2000)"]
        C3["Certified Thana Legal English Translation"]
        C4["Empathetic Native Voice Guidance Generation"]
        C5["Offline Resilient BNS Knowledge Base (Fallback)"]
    end
    
    C --> Legal_Core
    
    Legal_Core --> D["🔊 Regional Neural Voice Assistant (TTS)"]
    D -->|"Speaks Calming Legal Guidance Aloud"| E["📱 Citizen Cellular Line / Browser Speaker"]
    
    Legal_Core --> F["📄 Official CCTNS FORM - IF1 Generator"]
    F -->|"Google Noto Sans Unicode Fonts (Telugu & Devanagari)"| G["🏛️ Xerox-Ready Official Police FIR PDF (Sec 173 BNSS)"]
    G --> H["👮 Local Police Station Submission & Physical Verification"]
```

---

## 🌟 Key Capabilities

### 1. High-Precision Multilingual Voice Triage
- 1-tap language switching for **Telugu (`te-IN`)**, **हिन्दी (`hi-IN`)**, and **English (`en-IN`)**.
- Filtered casual greetings and voice tests (e.g. *"ఈరోజు ఎలా ఉన్నారు అందరూ"* or *"नमस्ते कैसे हैं"*) to prevent false crime classifications.

### 2. State-of-the-Art Legal Reasoning (Google Gemini 2.5 Flash)
- Analyzes unstructured, panicked citizen voice statements in real-time.
- Cites statutory provisions, maximum imprisonment penalties, and incident-specific justifications under **Bharatiya Nyaya Sanhita (BNS 2023)** and the **IT Act 2000**.
- Supported legal domains:
  - **Financial Cyber Fraud:** Sec 318(4) BNS, Sec 66C & 66D IT Act, Sec 316(2) BNS.
  - **Digital Arrest Extortion:** Sec 308(2) BNS, Sec 204 BNS, Sec 318(4) BNS, Sec 66D IT Act.
  - **Theft & House Burglary:** Sec 303(2) BNS, Sec 305 BNS, Sec 331(4) BNS.
  - **Farmland Encroachment & Trespass:** Sec 329(3) BNS, Sec 351(3) BNS, Sec 324(4) BNS.
  - **Assault & Grievous Hurt:** Sec 115(2) BNS, Sec 117(2) BNS, Sec 126(2) BNS.
  - **Domestic Cruelty & Women Safety:** Sec 85 BNS, Sec 74 BNS, Sec 79 BNS.
  - **Hit & Run / Rash Driving:** Sec 106(2) BNS, Sec 106(1) BNS, Sec 281 BNS.
  - **Job & Visa Forgery:** Sec 318(4) BNS, Sec 336(3) BNS, Sec 340(2) BNS.

### 3. Authentic Police FIR Standard (FORM - IF1)
- Redesigned to strictly match the official Indian Police **FORM - IF1 (Integrated Form) First Information Report (Under Section 173 BNSS)**.
- Features all 13 official numbered clauses:
  1. District, P.S., Year, FIR No., Date.
  2. Acts & Sections (BNS 2023 & IT Act).
  3. Occurrence of Offence & General Diary (GD) Reference.
  4. Type of Information (Telephonic Oral Deposition).
  5. Place of Occurrence.
  6. Complainant Details (Carrier-verified).
  7. Accused / Suspect Particulars.
  8. Reason for Delay (Nil - Real-time).
  9. Property Stolen & Total Value.
  12. First Information Contents (Certified Telephonic Deposition - Bilingual Vernacular + Legal English).
  13. Action Taken (Sec 173 BNSS Registration & Sec 94 BNSS Freezing).
  - Physical signature blocks for both Complainant and Station House Officer (SHO).

### 4. Zero-Missing-Glyph Indic Typography
- Bundles Google **Noto Sans Telugu** and **Noto Sans Devanagari** Unicode fonts.
- Spoken vernacular statements render natively in crisp, clear Indic script on the generated PDF without square missing glyphs (`■■■■`).

---

## 🚀 Quickstart Guide

### 1. Local Python Setup
```bash
git clone https://github.com/BollareddyPranoyRaj/nyayavaani.git
cd nyayavaani

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Start FastAPI server
uvicorn backend.app:app --host 0.0.0.0 --port 8000 --reload
```
Open **`http://localhost:8000`** in your browser.

### 2. Environment Variables (.env)
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

### 3. Docker Launch
```bash
docker compose up
```

---

## 🧪 Testing the System

Run the comprehensive unit and integration test suite:
```bash
source venv/bin/activate
python tests/test_system.py
```

Expected output:
```
Testing Legal Reasoning...
✓ Legal Reasoning tests passed.
Testing Official FORM - IF1 FIR PDF Generation...
✓ PDF generated successfully (size: ~19.5 KB).
Testing FastAPI Endpoints...
✓ All API endpoint tests passed.

🎉 ALL TESTS PASSED SUCCESSFULLY! The system is rock-solid.
```

---

## 📂 Project Structure

```
nyayavaani/
├── backend/
│   ├── app.py                   # FastAPI application & REST endpoints
│   ├── config.py                # Environment and path configurations
│   ├── gemini_engine.py         # Google Gemini 2.5 Flash legal reasoning engine
│   ├── legal_db.py              # BNS 2023 & IT Act 2000 statutory database & offline triage
│   ├── presets.py               # Pre-loaded realistic telephonic case scenarios
│   ├── fir_generator.py         # CCTNS FORM - IF1 police PDF generator (ReportLab)
│   ├── fonts/                   # Bundled Unicode Indic fonts (Telugu & Devanagari)
│   │   ├── NotoSansTelugu-Regular.ttf
│   │   └── NotoSansDevanagari-Regular.ttf
│   ├── jurisdiction_engine.py   # Pin code and jurisdictional Thana router
│   └── telephony_webhook.py     # Webhook handlers for incoming telephonic calls
├── frontend/
│   ├── index.html               # Dual-mode Citizen & Police Thana Dashboard
│   ├── css/
│   │   └── style.css            # Responsive layout & theme styles
│   └── js/
│       └── app.js               # Web Speech STT, regional voice TTS & UI logic
├── generated_firs/              # Generated official police FIR PDFs
├── tests/
│   └── test_system.py           # End-to-end verification tests
├── Dockerfile                   # Production container definition
├── docker-compose.yml           # Local container orchestration
├── Procfile                     # Cloud deployment configuration
└── requirements.txt             # Python dependencies
```

---

## 📜 License
This project is open-source and licensed under the [MIT License](LICENSE).
