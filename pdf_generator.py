from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def save_pdf(content):
    file_name = "research_paper.pdf"

    c = canvas.Canvas(file_name, pagesize=letter)
    width, height = letter

    x = 40
    y = height - 40

    for line in content.split("\n"):
        c.drawString(x, y, line)
        y -= 15

        if y < 40:
            c.showPage()
            y = height - 40

    c.save()

    print(f" PDF saved as {file_name}")