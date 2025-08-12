import os
import pymupdf

os.makedirs("./pdf/pages", exist_ok=True)

doc = pymupdf.open("./pdf/document.pdf")

for i in range(len(doc)):
    new_doc = pymupdf.open()  # empty PDF
    new_doc.insert_pdf(doc, from_page=i, to_page=i)
    new_doc.save(f"./pdf/pages/page_{i+1}.pdf")
    print(f"Saved page {i+1} as separate PDF.")