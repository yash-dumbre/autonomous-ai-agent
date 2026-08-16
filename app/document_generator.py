import os
from datetime import datetime
from docx import Document
from docx.shared import Pt


class DocumentGenerator:

    def generate(self, content: str):

        os.makedirs("generated", exist_ok=True)

        filename = f"generated/proposal_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"

        doc = Document()

        title = doc.add_heading("AI Generated Business Document", level=1)
        title.runs[0].font.size = Pt(22)

        for line in content.split("\n"):

            line = line.strip()

            if not line:
                continue

            # Markdown headings
            if line.startswith("# "):
                doc.add_heading(line.replace("# ", ""), level=1)

            elif line.startswith("## "):
                doc.add_heading(line.replace("## ", ""), level=2)

            elif line.startswith("### "):
                doc.add_heading(line.replace("### ", ""), level=3)

            else:
                doc.add_paragraph(line)

        doc.save(filename)

        return filename