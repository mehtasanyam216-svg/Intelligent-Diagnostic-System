from datetime import datetime

from fpdf import FPDF


def _clean(value):
    # The built-in PDF fonts only cover Latin-1, so other scripts become "?"
    return str(value).encode("latin-1", "replace").decode("latin-1")


def build_report(brand, patient, title, headline, summary, rows, note):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Header band
    pdf.set_fill_color(15, 157, 138)
    pdf.rect(0, 0, 210, 26, "F")
    pdf.set_xy(15, 8)
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 10, _clean(brand))

    # Title and patient
    pdf.set_text_color(22, 37, 43)
    pdf.set_xy(15, 38)
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 9, _clean(title), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(94, 113, 121)
    pdf.cell(
        0, 6,
        _clean(f"Patient: {patient['name']} (age {patient['age']}, #{patient['id']})"),
        new_x="LMARGIN", new_y="NEXT",
    )
    pdf.cell(
        0, 6, datetime.now().strftime("Generated %d %b %Y, %H:%M"),
        new_x="LMARGIN", new_y="NEXT",
    )
    pdf.ln(6)

    # Result
    pdf.set_text_color(22, 37, 43)
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, _clean(headline), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 7, _clean(summary), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(6)

    # Details table
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Details", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 10)
    for label, value in rows:
        pdf.cell(90, 8, _clean(label), border="B")
        pdf.cell(0, 8, _clean(value), border="B", new_x="LMARGIN", new_y="NEXT")

    # Disclaimer
    pdf.ln(10)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(94, 113, 121)
    pdf.multi_cell(0, 5, _clean(note), new_x="LMARGIN", new_y="NEXT")

    return bytes(pdf.output())