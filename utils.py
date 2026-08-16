import re
def format_context(docs):
    context = ""
    for i, doc in enumerate(docs, 1):
        page = doc.metadata["page_label"]
        text = clean_text(text=doc.page_content)

        context += f"""
            [SOURCE: {i}] (PAGE: {page})
            Content: {text}
        """

    print(f"Context {context}")
    return context

# Learn about the methods a bit
def clean_text(text):
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text) # replaces white space characters
    return text.strip() # trim from start and end