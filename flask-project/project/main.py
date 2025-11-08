from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import uuid
from datetime import datetime, timedelta

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///apikeys.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# API Key model
class APIKey(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(100), unique=True, nullable=False)
    user = db.Column(db.String(50), nullable=False)
    active = db.Column(db.Boolean, default=True)
    expiry = db.Column(db.DateTime, nullable=True)

with app.app_context():
    db.create_all()

# Generate API key
@app.route("/generate-key/<username>", methods=["POST"])
def generate_key(username):
    key = str(uuid.uuid4())  # random unique key
    expiry = datetime.utcnow() + timedelta(days=30)  # key valid 30 days
    new_key = APIKey(key=key, user=username, expiry=expiry)
    db.session.add(new_key)
    db.session.commit()
    return jsonify({"api_key": key, "user": username, "expiry": expiry.isoformat()})


# Middleware check
@app.before_request
def authenticate_api_key():
    if request.endpoint in ["public", "generate_key"]:
        return None

    api_key = request.headers.get("X-API-KEY")
    if not api_key:
        return jsonify({"error": "Missing API key"}), 401

    key_obj = APIKey.query.filter_by(key=api_key, active=True).first()
    if not key_obj:
        return jsonify({"error": "Invalid API key"}), 401

    if key_obj.expiry and key_obj.expiry < datetime.utcnow():
        return jsonify({"error": "API key expired"}), 403


@app.route("/public")
def public():
    return jsonify({"message": "This is a public endpoint."})

@app.route("/secure-data")
def secure_data():
    return jsonify({"message": "You accessed secure data with a valid API key."})

if __name__ == "__main__":
    app.run(debug=True)


# 0cd4d337-bc37-4c7f-9f04-4c3491abd031