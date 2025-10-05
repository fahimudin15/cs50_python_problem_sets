from fpdf import FPDF
from fpdf.enums import XPos, YPos

class Shirtificate(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 24)
        self.cell(0, 20, "CS50 Shirtificate", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

def main():
    name = input("Name: ")

    pdf = Shirtificate(orientation="P", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    # Add shirt image centered
    pdf.image("shirtificate.png", x=25, y=80, w=160)

    # Overlay name in white text
    pdf.set_font("Helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(0, 145)
    pdf.cell(210, 10, f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")

if __name__ == "__main__":
    main()
