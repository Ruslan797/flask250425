from flask import Blueprint, request, jsonify
from typing import Any
from pydantic import ValidationError
from sqlalchemy.exc import SQLAlchemyError

from src.dtos.questions import PollCreateRequest, PollResponse, PollUpdateRequest
from src.models import Poll, PollOption, Category
from src.core.db import db

questions_bp = Blueprint("questions", __name__, url_prefix="/questions")


#  Получение списка опросов (GET /questions)
@questions_bp.route("", methods=["GET"])
def list_of_questions():
    polls = Poll.query.all()
    polls_response = [PollResponse.model_validate(poll).model_dump() for poll in polls]
    return jsonify(polls_response)


#  Создание нового опроса
@questions_bp.route("/create", methods=["POST"])
def create_new_question():
    try:
        raw_data: dict[str, Any] = request.get_json()

        if not raw_data:
            return jsonify(
                {
                    "error": "Validation Error",
                    "message": "Сырых данных не обнаружено",
                }
            ), 400

        poll_data = PollCreateRequest.model_validate(raw_data)

        # Проверка существования категории
        category = Category.query.get(poll_data.category_id)
        if not category:
            return jsonify(
                {
                    "error": "Validation Error",
                    "message": "Указанная категория не найдена",
                }
            ), 400

        # Создаём Poll без options
        poll_dict: dict[str, Any] = poll_data.model_dump(exclude={"options"})
        poll: Poll = Poll(**poll_dict)

        db.session.add(poll)
        db.session.flush()  # получаем poll.id до commit

        # Добавляем options
        for opt in poll_data.options:
            option: PollOption = PollOption(poll_id=poll.id, text=opt.text)
            poll.options.append(option)

        db.session.commit()
        db.session.refresh(poll)

        poll_response: dict[str, Any] = PollResponse.model_validate(poll).model_dump()
        return jsonify(poll_response), 201

    except ValidationError as exc:
        return jsonify({"error": "Validation Error", "message": exc.errors()}), 400
    except SQLAlchemyError as exc:
        db.session.rollback()
        return jsonify({"error": "Database Error", "message": str(exc)}), 400
    except Exception as exc:
        return jsonify({"error": "Unexpected Error", "message": str(exc)}),

