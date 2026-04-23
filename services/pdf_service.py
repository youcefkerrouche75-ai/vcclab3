from utils.base64_utils import encode, decode
import A3

def generate_pdfa3(data):
    pdf = decode(data["pdf"]["content"])
    xml = decode(data["xml"]["content"])

    result = A3.generate_pdfa3(pdf, xml, [], None, None)

    return encode(result)


def extract_pdfa3(data):
    pdf = decode(data["pdfa3"]["content"])

    result = A3.extract_attachments(pdf)

    return {
        "attachments": [],
        "xml": {
            "content": encode(result["xml"]["content"]),
            "mimeType": "application/xml",
            "filename": "metadata.xml"
        }
    }