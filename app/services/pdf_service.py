from fpdf import FPDF  # Mudança aqui: fpdf ao invés de fpdf2
from io import BytesIO

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'CV Master', 0, 1, 'C')

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def generate_pdf(resume_data: dict) -> BytesIO:
    """
    Generates a PDF resume from the provided data.

    Args:
        resume_data: A dictionary containing the resume content.

    Returns:
        A BytesIO object containing the generated PDF.
    """
    # Usar tamanho customizado (216mm x 279mm)
    pdf = PDF(unit='mm', format=(216, 279))
    pdf.set_margins(left=12.7, top=14.1, right=12.7)
    pdf.set_auto_page_break(auto=True, margin=4.9)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Add content to the PDF
    for key, value in resume_data.items():
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, key.replace("_", " ").title(), 0, 1)
        pdf.set_font('Arial', '', 12)
        if isinstance(value, list):
            for item in value:
                if isinstance(item, dict):
                    for sub_key, sub_value in item.items():
                        pdf.multi_cell(0, 10, f'{sub_key.replace("_", " ").title()}: {sub_value}')
                else:
                    pdf.multi_cell(0, 10, str(item))
        else:
            pdf.multi_cell(0, 10, str(value))
        pdf.ln(5)

    pdf_output = BytesIO()
    pdf_string = pdf.output(dest='S').encode('latin-1')
    pdf_output.write(pdf_string)
    pdf_output.seek(0)
    return pdf_output
