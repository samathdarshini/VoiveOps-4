
from pathlib import Path
import re
from pypdf import PdfReader


project_folder = Path(__file__).resolve().parent.parent
manual_folder = project_folder / "knowledge_base"


def read_manuals():

    documents = []

    if not manual_folder.exists():
        return documents

    for file in manual_folder.iterdir():

        if file.suffix.lower() == ".txt":

            text = file.read_text(
                encoding="utf-8"
            )

            documents.append({
                "source": file.name,
                "page": "Text file",
                "content": text
            })

        elif file.suffix.lower() == ".pdf":

            pdf = PdfReader(file)

            for page_number, page in enumerate(pdf.pages, start=1):

                text = page.extract_text() or ""

                documents.append({
                    "source": file.name,
                    "page": page_number,
                    "content": text
                })

    return documents


def search_manual(query):

    documents = read_manuals()

    query_words = set(
        re.findall(r"[a-zA-Z0-9]+", query.lower())
    )

    results = []

    for document in documents:

        manual_words = set(
            re.findall(
                r"[a-zA-Z0-9]+",
                document["content"].lower()
            )
        )

        score = len(query_words.intersection(manual_words))

        if score > 0:

            results.append({
                "source": document["source"],
                "page": document["page"],
                "score": score,
                "content": document["content"][:500]
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:3]
