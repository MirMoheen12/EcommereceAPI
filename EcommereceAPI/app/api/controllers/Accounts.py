from flask import Blueprint, jsonify, request

accounts_bp = Blueprint("accounts_bp", __name__)

@accounts_bp.route("/accounts/test", methods=["GET"])
def test():
    """
    Test Account API
    ---
    responses:
      200:
        description: API is working
    """
    return jsonify({"message": "Accounts API working"})
