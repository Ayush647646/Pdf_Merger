import PyPDF2
pdfiles = ["1.pdf", "2.pdf"]
merger = PyPDF2.PdfMerger()
for file in pdfiles:
    pdfiles = open(file, "rb")
    pdfReader = PyPDF2.PdfReader(pdfiles)
    merger.append(pdfReader)
pdfiles.close()
merger.write("merged.pdf")