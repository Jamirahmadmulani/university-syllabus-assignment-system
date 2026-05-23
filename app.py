from flask import Flask
from models.models import db
from controllers.student_controller import student_bp
from controllers.admin_controller import admin_bp
import os

app = Flask(__name__)

# Load configuration
app.config.from_object("config")

# Gemini API key env mein set karo
os.environ["GROQ_API_KEY"] = app.config.get("GROQ_API_KEY", "")

# Initialize Database
db.init_app(app)


# Register Blueprints
app.register_blueprint(student_bp)
app.register_blueprint(admin_bp)

# Create tables if not exist
with app.app_context():
    db.create_all()

# Ensure upload folder exists
if not os.path.exists(app.config["UPLOAD_FOLDER"]):
    os.makedirs(app.config["UPLOAD_FOLDER"])

# Run Server
if __name__ == "__main__":
    app.run(debug=True)