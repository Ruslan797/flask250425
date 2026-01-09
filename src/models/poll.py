# from src.core.db import db
#
#
# class Poll(db.Model):
#     __tablename__ = "polls"
#
#     id = db.Column(db.Integer, primary_key=True, autoincrement=True)
#
#     title = db.Column(db.String(255), nullable=False)
#     description = db.Column(db.Text, nullable=True)
#
#
#     category_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=False)
#     category = db.relationship("Category", back_populates="polls", lazy=True)
#
#
#     options = db.relationship(
#         "PollOption",
#         back_populates="poll",
#         cascade="all, delete-orphan",
#         lazy=True,
#     )
#
#
#     votes = db.relationship(
#         "Vote",
#         back_populates="poll",
#         cascade="all, delete-orphan",
#         lazy=True,
#     )
#
#
#     statistics = db.relationship(
#         "PollStatistics",
#         back_populates="poll",
#         uselist=False,
#         cascade="all, delete-orphan",
#         lazy=True,
#     )
#
#
# class PollOption(db.Model):
#     __tablename__ = "poll_options"
#
#     id = db.Column(db.Integer, primary_key=True, autoincrement=True)
#     poll_id = db.Column(db.Integer, db.ForeignKey("polls.id"), nullable=False)
#     text = db.Column(db.String(255), nullable=False)
#
#     poll = db.relationship("Poll", back_populates="options", lazy=True)
#     votes = db.relationship(
#         "Vote",
#         back_populates="option",
#         cascade="all, delete-orphan",
#         lazy=True,
#     )

# from src.core.db import db
#
#
# class Poll(db.Model):
#     __tablename__ = "polls"
#
#     id = db.Column(db.Integer, primary_key=True, autoincrement=True)
#
#     title = db.Column(db.String(255), nullable=False)
#     description = db.Column(db.Text, nullable=True)
#
#     category_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=False)
#     category = db.relationship("Category", back_populates="polls", lazy=True)
#
#     options = db.relationship(
#         "PollOption",
#         back_populates="poll",
#         cascade="all, delete-orphan",
#         lazy=True,
#     )
#
#     votes = db.relationship(
#         "Vote",
#         back_populates="poll",
#         cascade="all, delete-orphan",
#         lazy=True,
#     )
#
#     statistics = db.relationship(
#         "PollStatistics",
#         back_populates="poll",
#         uselist=False,
#         cascade="all, delete-orphan",
#         lazy=True,
#     )
#
#
# class PollOption(db.Model):
#     __tablename__ = "poll_options"
#
#     id = db.Column(db.Integer, primary_key=True, autoincrement=True)
#     poll_id = db.Column(db.Integer, db.ForeignKey("polls.id"), nullable=False)
#     text = db.Column(db.String(255), nullable=False)
#
#     poll = db.relationship("Poll", back_populates="options", lazy=True)
#     votes = db.relationship(
#         "Vote",
#         back_populates="option",
#         cascade="all, delete-orphan",
#         lazy=True,
#     )
from datetime import datetime

from src.core.db import db


class Poll(db.Model):
    __tablename__ = "polls"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)

    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)

    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime, nullable=True)

    is_active = db.Column(db.Boolean, default=True, nullable=False)
    is_anonymous = db.Column(db.Boolean, default=True, nullable=False)

    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=False)
    category = db.relationship("Category", back_populates="polls", lazy=True)

    options = db.relationship(
        "PollOption",
        back_populates="poll",
        cascade="all, delete-orphan",
        lazy=True,
    )

    votes = db.relationship(
        "Vote",
        back_populates="poll",
        cascade="all, delete-orphan",
        lazy=True,
    )

    statistics = db.relationship(
        "PollStatistics",
        back_populates="poll",
        uselist=False,
        cascade="all, delete-orphan",
        lazy=True,
    )


class PollOption(db.Model):
    __tablename__ = "poll_options"

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    poll_id = db.Column(db.Integer, db.ForeignKey("polls.id"), nullable=False)
    text = db.Column(db.String(255), nullable=False)

    poll = db.relationship("Poll", back_populates="options", lazy=True)
    votes = db.relationship(
        "Vote",
        back_populates="option",
        cascade="all, delete-orphan",
        lazy=True,
    )


