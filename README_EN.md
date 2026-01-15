PDF Assembler v1.0 📄⚖️

PDF Assembler is a desktop solution designed for the digitalization, alignment, and batch processing of printed documents and books.

It is specifically designed to handle documents scanned from an ADF (Automatic Document Feeder) using a naming convention: A_xx.jpg in ascending order for front pages (obverse) and R_xx.jpg in descending order for back pages (reverse). This allows a stack of pages to be scanned on one side, flipped vertically (long edge for A4), and scanned on the other. The application automatically shuffles, processes, and merges them into a single, ordered PDF.

Built on the principles of efficiency and digital preservation, this software automates the workflow from image preparation to the creation of PDF/A files with high-precision OCR.

    Note: It is recommended to enable the "Auto-Deskew" function on your scanner when using the ADF. Although the application's algorithm corrects page alignment, hardware-level alignment ensures the best possible results in difficult scenarios.

File Preparation (Use Case: Brother Multi-function Printers)

The application workflow is optimized for Brother devices. Here is how to configure the JPG generation:

<img width="713" height="368" alt="imagen" src="https://github.com/user-attachments/assets/dd314015-91d9-4980-889e-05737defe9c0" />


<img width="572" height="512" alt="imagen" src="https://github.com/user-attachments/assets/721ffc60-9403-4900-88d6-d3fbc9e2570e" />


<img width="543" height="317" alt="imagen" src="https://github.com/user-attachments/assets/f5ecf035-8237-4064-a612-c61a4b609bff" />


<img width="445" height="468" alt="imagen" src="https://github.com/user-attachments/assets/6352a798-3728-4613-9e0e-e51cbcf2afc4" />

By setting the prefix to "A" for Fronts and "R" for Backs, the scanner generates the reverse pages from the last sheet to the first. The program then shuffles them perfectly with the front pages.
✨ Key Features

    Smart Geometric Alignment (v1.0): An algorithm based on text-mass analysis and Hough transforms to correct skews in high-resolution scans (up to 1200 DPI).

    Modular Processing: Intuitive control panel to toggle deskew, background cleaning, contrast enhancement, and binarization.

    Integrated OCR Engine: Searchable text layer generation via Tesseract OCR, optimized for the PDF/A long-term archiving standard.

    Hybrid Architecture: Supports both a modern GUI (built with CustomTkinter) and a Command Line Interface (CLI) for automation.

    Path Management: Full integration with Windows environment variables, organizing projects into dedicated folders within the user's Documents directory.

🚀 Installation and Usage
System Requirements

    Windows 10 or later.

    Tesseract OCR and Ghostscript (automatically installed by the setup script).

Installation

    Download PDF_Assembler.py and install.bat.

    Run install.bat as Administrator.

    The script will automatically create the folder structure, configure system environment variables, and install all required dependencies.

CLI Mode

To integrate the assembler into automated scripts:
Bash

pdf_assembler --folios 50 --deskew --ocr

🛠️ Built With

    Python 3.10+

    OpenCV: Computer vision for alignment.

    Pillow (PIL): Image manipulation and enhancement.

    OCRmyPDF & Tesseract: Optical Character Recognition engines.

    CustomTkinter: Modern and adaptive UI.

📜 License

This project is licensed under the GNU General Public License v3.0. "We believe knowledge should be shared. The freedom to study, modify, and redistribute software is essential for technological progress and transparency in document management."
