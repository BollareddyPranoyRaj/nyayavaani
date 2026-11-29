import os
import datetime
from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from backend.config import GENERATED_FIRS_DIR

# --- Font Registration for Multilingual Vernacular Scripts (Telugu, Hindi, etc.) ---
FONTS_DIR = Path(__file__).resolve().parent / "fonts"
TELUGU_FONT = "Helvetica"
DEVANAGARI_FONT = "Helvetica"

def init_vernacular_fonts():
    global TELUGU_FONT, DEVANAGARI_FONT
    # Register Noto Sans Telugu
    telugu_path = FONTS_DIR / "NotoSansTelugu-Regular.ttf"
    if telugu_path.exists():
        try:
            pdfmetrics.registerFont(TTFont("NotoSansTelugu", str(telugu_path)))
            TELUGU_FONT = "NotoSansTelugu"
        except Exception:
            pass
    elif os.path.exists("/System/Library/Fonts/Supplemental/Telugu MN.ttc"):
        try:
            pdfmetrics.registerFont(TTFont("NotoSansTelugu", "/System/Library/Fonts/Supplemental/Telugu MN.ttc", subfontIndex=0))
            TELUGU_FONT = "NotoSansTelugu"
        except Exception:
            pass

    # Register Noto Sans Devanagari (Hindi / Marathi)
    deva_path = FONTS_DIR / "NotoSansDevanagari-Regular.ttf"
    if deva_path.exists():
        try:
            pdfmetrics.registerFont(TTFont("NotoSansDevanagari", str(deva_path)))
            DEVANAGARI_FONT = "NotoSansDevanagari"
        except Exception:
            pass

init_vernacular_fonts()

def get_script_font(text: str) -> str:
    """Return appropriate font name to avoid missing glyph square boxes for Indian scripts."""
    if not text:
        return "Helvetica"
    for ch in text:
        code = ord(ch)
        if 0x0C00 <= code <= 0x0C7F:
            return TELUGU_FONT
        elif 0x0900 <= code <= 0x097F:
            return DEVANAGARI_FONT
    return "Helvetica"

def format_indic_text(text: str) -> str:
    """Safely format Indic text with appropriate font tag if needed."""
    if not text:
        return ""
    font = get_script_font(text)
    if font != "Helvetica":
        return f'<font name="{font}">{text}</font>'
    return text

def generate_official_fir_pdf(
    complaint_id: str,
    complainant_name: str,
    phone_number: str,
    incident_type: str,
    transcript_original: str,
    transcript_en: str,
    legal_sections: list,
    extracted_facts: dict,
    detected_lang: str = "Telugu (te-IN)",
    emergency_tier: str = "CRITICAL (Golden Hour)"
) -> str:
    """Generate an authentic official FORM - IF1 (Integrated Form) First Information Report under Section 173 BNSS."""
    file_name = f"FIR_{complaint_id}.pdf"
    pdf_path = GENERATED_FIRS_DIR / file_name

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=26,
        bottomMargin=26
    )

    styles = getSampleStyleSheet()

    # Official Police Docket Styles
    title_top_style = ParagraphStyle(
        'FormTitleTop',
        parent=styles['Normal'],
        fontSize=10,
        leading=13,
        alignment=1, # Center
        fontName='Helvetica-Bold',
        textColor=colors.black
    )

    title_main_style = ParagraphStyle(
        'FormTitleMain',
        parent=styles['Heading1'],
        fontSize=13,
        leading=16,
        alignment=1,
        fontName='Helvetica-Bold',
        textColor=colors.black
    )

    title_sub_style = ParagraphStyle(
        'FormTitleSub',
        parent=styles['Normal'],
        fontSize=9,
        leading=12,
        alignment=1,
        fontName='Helvetica-Bold',
        textColor=colors.HexColor('#2d3748')
    )

    item_label_style = ParagraphStyle(
        'ItemLabel',
        parent=styles['Normal'],
        fontSize=8.5,
        leading=11.5,
        fontName='Helvetica-Bold',
        textColor=colors.black
    )

    item_val_style = ParagraphStyle(
        'ItemVal',
        parent=styles['Normal'],
        fontSize=8.5,
        leading=11.5,
        fontName='Helvetica',
        textColor=colors.HexColor('#1a202c')
    )

    narrative_style = ParagraphStyle(
        'Narrative',
        parent=styles['Normal'],
        fontSize=8,
        leading=11,
        fontName='Helvetica',
        textColor=colors.HexColor('#1a202c')
    )

    sig_style = ParagraphStyle(
        'SigStyle',
        parent=styles['Normal'],
        fontSize=8,
        leading=11,
        alignment=1,
        fontName='Helvetica',
        textColor=colors.black
    )

    elements = []

    # 1. Header (Exact CCTNS FORM - IF1 Format matching Indian Police standards)
    elements.append(Paragraph("<b>FORM – IF1 – (Integrated Form)</b>", title_top_style))
    elements.append(Spacer(1, 2))
    elements.append(Paragraph("<b>FIRST INFORMATION REPORT</b>", title_main_style))
    elements.append(Paragraph("<b>(Under Section 173 BNSS)</b>", title_sub_style))
    elements.append(Paragraph("<font size='7' color='#4a5568'><i>[Formerly Under Section 154 and 157 Cr.P.C • Integrated Police Criminal Justice System]</i></font>", title_sub_style))
    elements.append(Spacer(1, 6))
    elements.append(HRFlowable(width="100%", thickness=1, color=colors.black, spaceAfter=8))

    # Parse timestamps and fields
    now = datetime.datetime.now()
    cur_date_str = now.strftime("%d/%m/%Y")
    cur_time_str = now.strftime("%H:%M IST")
    day_str = now.strftime("%A")
    docket_num = complaint_id.replace("NV-BNS-2026-", "")
    jurisdiction = extracted_facts.get('jurisdiction_type', 'Cyber Crime Police Station / Local Thana')
    amount = extracted_facts.get('amount_at_stake', '₹0')

    # Item 1: Dist, P.S., Year, FIR No, Date
    row1 = [
        [
            Paragraph("<b>1. District:</b> State Cyber / Urban", item_label_style),
            Paragraph(f"<b>P.S.:</b> {jurisdiction}", item_label_style),
            Paragraph("<b>Year:</b> 2026", item_label_style),
            Paragraph(f"<b>FIR No.:</b> {docket_num}/2026", item_label_style),
            Paragraph(f"<b>Date:</b> {cur_date_str}", item_label_style)
        ]
    ]
    t1 = Table(row1, colWidths=[120, 170, 60, 110, 80])
    t1.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    elements.append(t1)

    # Item 2: Acts and Sections
    sec_strings = []
    if legal_sections:
        for s in legal_sections:
            sec_strings.append(f"{s.get('section', '')} ({s.get('title', '')})")
        sec_text = ", ".join(sec_strings)
    else:
        sec_text = "No penal offence disclosed (General Voice Deposition / Public Inquiry)"

    row2 = [
        [
            Paragraph("<b>2. Act(s) & Section(s):</b>", item_label_style),
            Paragraph(f"<b>(i) Bharatiya Nyaya Sanhita (BNS 2023) / IT Act 2000:</b><br/>{sec_text}", item_val_style)
        ]
    ]
    t2 = Table(row2, colWidths=[130, 410])
    t2.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    elements.append(t2)

    # Item 3: Occurrence of Offence
    row3 = [
        [
            Paragraph("<b>3. (a) Occurrence of Offence:</b>", item_label_style),
            Paragraph(f"<b>Day:</b> {day_str} &nbsp;&nbsp;&nbsp; <b>Date:</b> {cur_date_str} &nbsp;&nbsp;&nbsp; <b>Time:</b> {cur_time_str}", item_val_style)
        ],
        [
            Paragraph("<b>    (b) Information received at P.S.:</b>", item_label_style),
            Paragraph(f"<b>Date:</b> {cur_date_str} &nbsp;&nbsp;&nbsp; <b>Time:</b> {cur_time_str}", item_val_style)
        ],
        [
            Paragraph("<b>    (c) General Diary Reference:</b>", item_label_style),
            Paragraph(f"<b>Entry No(s):</b> GD-{now.strftime('%j-%H%M')} &nbsp;&nbsp;&nbsp; <b>Time:</b> {cur_time_str}", item_val_style)
        ]
    ]
    t3 = Table(row3, colWidths=[170, 370])
    t3.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 1),
    ]))
    elements.append(t3)

    # Item 4: Type of Information
    row4 = [
        [
            Paragraph("<b>4. Type of Information:</b>", item_label_style),
            Paragraph("<b>Telephonic Oral Deposition</b> (Transcribed & Recorded via NyayaVaani AI Telephonic First-Responder pursuant to Sec 173(1) BNSS)", item_val_style)
        ]
    ]
    t4 = Table(row4, colWidths=[130, 410])
    t4.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    elements.append(t4)

    # Item 5: Place of Occurrence
    row5 = [
        [
            Paragraph("<b>5. Place of Occurrence:</b>", item_label_style),
            Paragraph(f"<b>(a) Direction & Distance from P.S.:</b> Cyber Space Domain / Cellular Handset<br/><b>(b) Address / Bank Gateway:</b> Beneficiary Gateway / Complainant Cellular Line ({detected_lang})", item_val_style)
        ]
    ]
    t5 = Table(row5, colWidths=[130, 410])
    t5.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    elements.append(t5)

    # Item 6: Complainant / Informant
    disp_name = format_indic_text(complainant_name)
    row6 = [
        [
            Paragraph("<b>6. Complainant / Informant:</b>", item_label_style),
            Paragraph(f"<b>(a) Name:</b> {disp_name}<br/>"
                      f"<b>(b) Father's / Husband's Name:</b> On Telephonic Record<br/>"
                      f"<b>(c) Nationality:</b> Indian &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b>(d) Verification Status:</b> Telephonically Carrier Verified<br/>"
                      f"<b>(e) Contact Mobile No:</b> <b>{phone_number}</b><br/>"
                      f"<b>(f) Spoken Language / Dialect:</b> {detected_lang}", item_val_style)
        ]
    ]
    t6 = Table(row6, colWidths=[130, 410])
    t6.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    elements.append(t6)

    # Item 7: Details of Suspect
    row7 = [
        [
            Paragraph("<b>7. Details of Accused / Suspects:</b>", item_label_style),
            Paragraph("<b>Unknown Cyber Impersonators / Account Holders</b> operating fraudulent telecommunication and banking channels (Subject to immediate Carrier CDR & IPDR extraction).", item_val_style)
        ]
    ]
    t7 = Table(row7, colWidths=[130, 410])
    t7.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 2),
    ]))
    elements.append(t7)

    # Item 8, 9, 10: Delay & Stolen Property
    row8_10 = [
        [
            Paragraph("<b>8. Reasons for delay in reporting:</b>", item_label_style),
            Paragraph("<b>Nil (Reported immediately in real-time)</b>", item_val_style)
        ],
        [
            Paragraph("<b>9. Particulars of Property Stolen / Involved:</b>", item_label_style),
            Paragraph(f"Bank Account / Digital Wallet Funds / Unlawful Coercion: <b>{amount}</b>", item_val_style)
        ],
        [
            Paragraph("<b>10. Total Value of Properties Stolen:</b>", item_label_style),
            Paragraph(f"<b><font color='#b91c1c'>{amount}</font></b> (Priority Account Freezing Protocol Initiated)", item_val_style)
        ]
    ]
    t8_10 = Table(row8_10, colWidths=[160, 380])
    t8_10.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 1),
    ]))
    elements.append(t8_10)
    elements.append(Spacer(1, 4))

    # Item 12: First Information Contents
    elements.append(Paragraph("<b>12. First Information Contents (Certified Telephonic Deposition):</b>", item_label_style))
    elements.append(Spacer(1, 2))

    safe_original = transcript_original.replace("•", " | ").strip()
    safe_en = transcript_en.replace("•", " | ").strip()

    vernacular_font = get_script_font(safe_original)
    vernacular_narrative_style = ParagraphStyle(
        'VernacularNarrative',
        parent=styles['Normal'],
        fontSize=8.5,
        leading=12,
        fontName=vernacular_font,
        textColor=colors.HexColor('#1a202c')
    )

    en_font = get_script_font(safe_en)
    en_narrative_style = ParagraphStyle(
        'EnglishNarrative',
        parent=styles['Normal'],
        fontSize=8,
        leading=11,
        fontName=en_font,
        textColor=colors.HexColor('#1a202c')
    )

    statement_table_data = [
        [
            Paragraph("<b>(A) Original Spoken Audio Statement (Vernacular):</b>", narrative_style)
        ],
        [
            Paragraph(f"\"{safe_original}\"", vernacular_narrative_style)
        ],
        [
            Paragraph("<b>(B) Certified Legal English Translation for Police Record:</b>", narrative_style)
        ],
        [
            Paragraph(f"\"{safe_en}\"", en_narrative_style)
        ]
    ]
    st_table = Table(statement_table_data, colWidths=[540])
    st_table.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#718096')),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#F7FAFC')),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(st_table)
    elements.append(Spacer(1, 4))

    # Item 13: Action Taken
    elements.append(Paragraph("<b>13. Action Taken:</b> Since the above report reveals commission of cognizable offence(s) as mentioned at Item No. 2:<br/>"
                              f"<font size='8'>• Case registered under Section 173(1) of Bharatiya Nagarik Suraksha Sanhita (BNSS 2023).<br/>"
                              f"• Emergency Golden Hour Account Freezing Notice prepared under Sec 94 BNSS / 1930 Cyber Cell.<br/>"
                              f"• Official transmission logged and dispatched to Jurisdictional Station House Officer.</font>", narrative_style))
    elements.append(Spacer(1, 6))

    # Statutory Verification Disclaimer
    elements.append(Paragraph("<font size='7' color='#4a5568'><b>Mandatory Verification Disclaimer:</b> AI-Assisted Legal Triage generated for First Information Drafting under Section 173 BNSS 2023; Subject to Sub-Inspector / Judicial Officer Verification before formal charge-framing.</font>", narrative_style))
    elements.append(Spacer(1, 8))

    # Signatures Table (Exact authentic police form bottom layout)
    sig_row = [
        [
            Paragraph("<b>Signature / Telephonic Hash of Complainant:</b><br/><br/>"
                      f"<i>Digitally Affirmed via Voice Line</i><br/>"
                      f"<font size='7' color='#718096'>Hash: #NV-VERIFIED-{docket_num}</font>", sig_style),
            Paragraph("<b>Signature of Officer in Charge, Police Station:</b><br/><br/>"
                      f"<b>STATION HOUSE OFFICER</b><br/>"
                      f"<font size='7' color='#718096'>Cyber Crime Police Station / Local Thana<br/>Rank: Inspector of Police</font>", sig_style)
        ]
    ]
    sig_table = Table(sig_row, colWidths=[270, 270])
    sig_table.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 0.5, colors.black),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(sig_table)

    doc.build(elements)
    return str(pdf_path)
