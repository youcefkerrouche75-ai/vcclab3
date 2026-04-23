from flask import Flask
from flasgger import Swagger
from routes.pdf_routes import pdf_bp

app = Flask(__name__)

# ✅ IMPORTANT: Swagger TEMPLATE GLOBAL
swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "PDF/A-3 API",
        "version": "1.0"
    },
    "securityDefinitions": {
        "Bearer": {
            "type": "apiKey",
            "name": "Authorization",
            "in": "header",
            "description": "Enter: Bearer <your_token>"
        }
    },
    "security": [
        {
            "Bearer": []
        }
    ]
}

swagger = Swagger(app, template=swagger_template)

app.register_blueprint(pdf_bp, url_prefix="/pdf-a3")

@app.route("/")
def home():
    return {"message": "API running"}

if __name__ == "__main__":
    app.run(debug=True)