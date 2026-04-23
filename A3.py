def generate_pdfa3(pdf, xml, attachments, lang, afrelationship):
    return pdf + b"---XML---" + xml


def extract_attachments(pdf):
    return {
        "attachments": [],
        "xml": {
            "content": b"<xml>data</xml>"
        }
    }