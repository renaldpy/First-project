from fpdf import FPDF

def main():
    inp = input("Enter your name: ")
    generate_img(inp)


def generate_img(s):
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()
    pdf.image('/workspaces/93073809/shirtificate/shirtificate.png', x = 0, y = 75)
    pdf.set_font("helvetica", "", 50)
    pdf.text(40, 50, "CS50 Shirtificate")
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("helvetica", "", 27)
    pdf.cell(200, 265, txt = f"{s} took CS50", border = 0, align = 'C')
    pdf.ln(0)
    pdf.output("shirtificate.pdf")



if __name__ == "__main__":
    main()


