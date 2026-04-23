from flask import Blueprint, request, jsonify
from services.pdf_service import generate_pdfa3, extract_pdfa3
from auth import token_required

pdf_bp = Blueprint("pdf", __name__)

# =========================
# GENERATE
# =========================
@pdf_bp.route("/generate", methods=["POST"])
@token_required
def generate():
    """
    Generate PDF/A-3
    ---
    tags:
      - PDF
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - pdf
            - xml
          properties:
            pdf:
              type: object
              properties:
                content:
                  type: string
                  example: "BASE64_PDF"
            xml:
              type: object
              properties:
                content:
                  type: string
                  example: "BASE64_XML"
    responses:
      200:
        description: OK
    """
    data = request.get_json()

    result = generate_pdfa3(data)

    return jsonify({
        "successful": True,
        "pdfa3": {
            "content": result
        }
    })


# =========================
# EXTRACT
# =========================
@pdf_bp.route("/extract", methods=["POST"])
@token_required
def extract():
    """
    Extract PDF/A-3
    ---
    tags:
      - PDF
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - pdfa3
          properties:
            pdfa3:
              type: object
              properties:
                content:
                  type: string
                  example: "BASE64_RESULT"
    responses:
      200:
        description: OK
    """
    data = request.get_json()

    result = extract_pdfa3(data)

    return jsonify({
        "successful": True,
        **result
    })