from fpdf import FPDF


class ShirtificatePDF(FPDF):
    def __init__(self, name):
        super().__init__(orientation="portrait", format="A4")
        self.name = name

    def header(self):
        self.set_font("Helvetica", "B", 30)
        self.cell(0, 20, "CS50 Shirtificate", align="C")


def main():
    name = input("Name: ")
    pdf = ShirtificatePDF(name)
    shirt_width = 150
    pdf.add_page()
    shirt_x = (pdf.epw - shirt_width) / 2 + 10
    shirt_y = 65
    text_height = 10
    text_y = shirt_y + (shirt_width - text_height) / 2
    
    pdf.image("./shirtificate.png", x=shirt_x, y=shirt_y, w=shirt_width)
    pdf.set_xy(shirt_x, text_y)
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(shirt_width, text_height, f"{pdf.name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()