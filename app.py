import os
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
from models import db, User, VaultItem
from crypto_utils import hash_password, verify_password, encrypt_text, decrypt_text
from auth import generate_token, auth_required


app = Flask(__name__)

# Database config: using a local SQLite file vault.db
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///vault.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Secret key used later for sessions / security things
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "devsecret")

# Initialize SQLAlchemy with this app
db.init_app(app)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/signup", methods=["POST"])
def signup():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "email and password required"}), 400

    # Check if user already exists
    existing = User.query.filter_by(email=email).first()
    if existing:
        return jsonify({"error": "email already registered"}), 400

    # Create new user with hashed password
    user = User(email=email, password_hash=hash_password(password))
    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "user created successfully"}), 201

@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "email and password required"}), 400

    user = User.query.filter_by(email=email).first()
    if not user or not verify_password(password, user.password_hash):
        return jsonify({"error": "invalid credentials"}), 401

    # ✅ Now return a JWT token
    token = generate_token(user.id)
    return jsonify({
        "message": "login successful",
        "token": token,
        "user_id": user.id
    })

@app.route("/api/me", methods=["GET"])
@auth_required
def me():
    """
    Example protected route.
    Returns the current logged-in user's info using the JWT token.
    """
    user = request.current_user
    return jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat()
    })

@app.route("/api/vault", methods=["POST"])
@auth_required
def create_vault_item():
    """
    Create a new encrypted vault item for the current user.
    Expects JSON: { "title": "...", "content": "...", "category": "note/password" }
    """
    data = request.get_json() or {}
    title = data.get("title")
    content = data.get("content", "")
    category = data.get("category", "note")

    if not title:
        return jsonify({"error": "title is required"}), 400

    encrypted = encrypt_text(content)
    item = VaultItem(
        title=title,
        encrypted_data=encrypted,
        category=category,
        user_id=request.current_user.id,
    )
    db.session.add(item)
    db.session.commit()

    return jsonify({
        "message": "vault item created",
        "id": item.id,
        "title": item.title,
        "category": item.category
    }), 201


@app.route("/api/vault", methods=["GET"])
@auth_required
def list_vault_items():
    """
    List all vault items for the current user (without decrypted content).
    """
    items = (
        VaultItem.query
        .filter_by(user_id=request.current_user.id)
        .order_by(VaultItem.created_at.desc())
        .all()
    )

    result = []
    for it in items:
        result.append({
            "id": it.id,
            "title": it.title,
            "category": it.category,
            "created_at": it.created_at.isoformat()
        })
    return jsonify(result)


@app.route("/api/vault/<int:item_id>", methods=["GET"])
@auth_required
def get_vault_item(item_id):
    """
    Get a single vault item with decrypted content.
    """
    item = VaultItem.query.filter_by(id=item_id, user_id=request.current_user.id).first()
    if not item:
        return jsonify({"error": "item not found"}), 404

    try:
        content = decrypt_text(item.encrypted_data)
    except Exception:
        content = "[decryption error]"

    return jsonify({
        "id": item.id,
        "title": item.title,
        "category": item.category,
        "content": content,
        "created_at": item.created_at.isoformat()
    })


@app.route("/api/vault/<int:item_id>", methods=["PUT"])
@auth_required
def update_vault_item(item_id):
    """
    Update title/content/category of an existing vault item.
    """
    item = VaultItem.query.filter_by(id=item_id, user_id=request.current_user.id).first()
    if not item:
        return jsonify({"error": "item not found"}), 404

    data = request.get_json() or {}

    if "title" in data:
        item.title = data["title"]
    if "content" in data:
        item.encrypted_data = encrypt_text(data["content"])
    if "category" in data:
        item.category = data["category"]

    db.session.commit()
    return jsonify({"message": "vault item updated"})


@app.route("/api/vault/<int:item_id>", methods=["DELETE"])
@auth_required
def delete_vault_item(item_id):
    """
    Delete a vault item.
    """
    item = VaultItem.query.filter_by(id=item_id, user_id=request.current_user.id).first()
    if not item:
        return jsonify({"error": "item not found"}), 404

    db.session.delete(item)
    db.session.commit()
    return jsonify({"message": "vault item deleted"})




# Create tables before first request
@app.before_first_request
def create_tables():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
