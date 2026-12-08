def page_chunks(pages, size=4, overlap=1):
    if not 0 <= overlap < size:
        raise ValueError("invalid overlap")
    for page, text in enumerate(pages, 1):
        words = text.split()
        for start in range(0, len(words), size-overlap):
            yield page, " ".join(words[start:start+size])
            if start + size >= len(words):
                break

pages = ["Returns require a receipt within thirty days", "Shipping takes five days"]
for page, text in page_chunks(pages):
    print(f"Page {page}: {text}")
