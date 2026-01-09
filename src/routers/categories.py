from flask import Blueprint, request, jsonify
from sqlalchemy.exc import SQLAlchemyError

from src.core.db import db
from src.models.category import Category

categories_bp = Blueprint("categories", __name__, url_prefix="/categories")


@categories_bp.route("", methods=["GET"])
def list_categories():
    """
    GET /categories
    Возвращает список категорий.
    """
    try:
        categories = Category.query.order_by(Category.id.asc()).all()
        return jsonify(
            [{"id": c.id, "name": c.name} for c in categories]
        ), 200
    except SQLAlchemyError as exc:
        return jsonify({"error": "Database Error", "message": str(exc)}), 500
    except Exception as exc:
        return jsonify({"error": "Unexpected Error", "message": str(exc)}), 500


@categories_bp.route("", methods=["POST"])
def create_category():
    """
    POST /categories
    Body: {"name": "..."}
    """
    try:
        data = request.get_json(silent=True) or {}
        name = data.get("name")

        if not isinstance(name, str) or not name.strip():
            return jsonify(
                {"error": "Validation Error", "message": "Field 'name' is required"}
            ), 400

        category = Category(name=name.strip())
        db.session.add(category)
        db.session.commit()

        return jsonify({"id": category.id, "name": category.name}), 201

    except SQLAlchemyError as exc:
        db.session.rollback()
        return jsonify({"error": "Database Error", "message": str(exc)}), 500
    except Exception as exc:
        db.session.rollback()
        return jsonify({"error": "Unexpected Error", "message": str(exc)}), 500


@categories_bp.route("/<int:category_id>", methods=["PUT"])
def update_category(category_id: int):
    """
    PUT /categories/<id>
    Body: {"name": "..."}
    """
    try:
        category = Category.query.get(category_id)
        if not category:
            return jsonify({"error": "Category not found"}), 404

        data = request.get_json(silent=True) or {}
        name = data.get("name")

        if not isinstance(name, str) or not name.strip():
            return jsonify(
                {"error": "Validation Error", "message": "Field 'name' is required"}
            ), 400

        category.name = name.strip()
        db.session.commit()

        return jsonify({"id": category.id, "name": category.name}), 200

    except SQLAlchemyError as exc:
        db.session.rollback()
        return jsonify({"error": "Database Error", "message": str(exc)}), 500
    except Exception as exc:
        db.session.rollback()
        return jsonify({"error": "Unexpected Error", "message": str(exc)}), 500


@categories_bp.route("/<int:category_id>", methods=["DELETE"])
def delete_category(category_id: int):
    """
    DELETE /categories/<id>
    """
    try:
        category = Category.query.get(category_id)
        if not category:
            return jsonify({"error": "Category not found"}), 404

        db.session.delete(category)
        db.session.commit()

        return jsonify({"message": f"Category {category_id} deleted"}), 200

    except SQLAlchemyError as exc:
        db.session.rollback()
        return jsonify({"error": "Database Error", "message": str(exc)}), 500
    except Exception as exc:
        db.session.rollback()
        return jsonify({"error": "Unexpected Error", "message": str(exc)}), 500
