from app.llm import llm


class Reflector:

    def review(self, document: str):

        prompt = f"""
You are a senior business analyst.

Review the following document.

Check for:

- Missing sections
- Grammar
- Professional tone
- Repetition
- Consistency

If the document is good,

reply ONLY

PASS

Otherwise rewrite the document.

Document:

{document}
"""

        response = llm.invoke(prompt)

        if response.strip().upper() == "PASS":
            return document, "PASS"

        return response, "IMPROVED"