import tkinter as tk
from tkinter import filedialog, messagebox
from PyPDF2 import PdfMerger, PdfReader, PdfWriter
import os

# ---------- MERGE ----------
def merge_pdf():
    print("Select multiple PDF files")

    files = filedialog.askopenfilenames(filetypes=[("PDF Files", "*.pdf")])

    if len(files) < 2:
        messagebox.showerror("Error", "Minimum 2 PDFs select pannunga!")
        return

    print("Merging files...")

    merger = PdfMerger()

    for pdf in files:
        merger.append(pdf)

    output_path = "merged.pdf"

    merger.write(output_path)
    merger.close()

    print("Merged file created: merged.pdf")
    print("Process completed successfully!")

    messagebox.showinfo("Success", "Merged PDF created!")

    os.startfile(output_path)


# ---------- SPLIT ----------
def split_pdf():
    file = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])

    if not file:
        return

    print("Splitting PDF...")

    reader = PdfReader(file)

    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)

        output_path = f"page_{i+1}.pdf"

        with open(output_path, "wb") as f:
            writer.write(f)

    print("PDF split completed successfully!")

    messagebox.showinfo("Success", "PDF split completed!")


# ---------- GUI ----------
root = tk.Tk()
root.title("PDF Manager")
root.geometry("350x300")

label = tk.Label(root, text="PDF Manager", font=("Arial", 18))
label.pack(pady=20)

merge_btn = tk.Button(root, text="Merge PDF", width=20, command=merge_pdf)
merge_btn.pack(pady=10)

split_btn = tk.Button(root, text="Split PDF", width=20, command=split_pdf)
split_btn.pack(pady=10)

exit_btn = tk.Button(root, text="Exit", width=20, command=root.quit)
exit_btn.pack(pady=10)

root.mainloop()
