from reportlab.pdfgen import canvas
import csv

def generate_certificate(name, course):
    file_path = f"../certificates/{name}.pdf"

    c = canvas.Canvas(file_path)
    c.setFont("Helvetica-Bold", 22)
    c.drawString(150, 750, "Certificate of Completion")

    c.setFont("Helvetica", 14)
    c.drawString(120, 700, f"This is to certify that {name}")
    c.drawString(120, 670, f"has successfully completed {course}.")

    c.save()
    print(f"Certificate generated for {name}")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        generate_certificate(row["name"], row["course"])