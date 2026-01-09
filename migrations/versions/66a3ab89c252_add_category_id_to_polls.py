"""add category_id to polls

Revision ID: 66a3ab89c252
Revises: b920bce12833
Create Date: 2026-01-09
"""
from alembic import op
import sqlalchemy as sa

revision = "66a3ab89c252"
down_revision = "b920bce12833"
branch_labels = None
depends_on = None


def _column_exists(table_name: str, column_name: str) -> bool:
    bind = op.get_bind()
    insp = sa.inspect(bind)
    cols = [c["name"] for c in insp.get_columns(table_name)]
    return column_name in cols


def _fk_exists(table_name: str, fk_name: str) -> bool:
    bind = op.get_bind()
    insp = sa.inspect(bind)
    fks = insp.get_foreign_keys(table_name)
    return any(fk.get("name") == fk_name for fk in fks)


def upgrade() -> None:
    fk_name = "polls_category_id_fkey"

    # 1) Добавляем колонку только если её ещё нет
    if not _column_exists("polls", "category_id"):
        op.add_column("polls", sa.Column("category_id", sa.Integer(), nullable=True))

    # 2) Создаём дефолтную категорию, если её нет
    op.execute(
        """
        INSERT INTO categories (name)
        SELECT 'Default' FROM DUAL
        WHERE NOT EXISTS (SELECT 1 FROM categories WHERE name = 'Default');
        """
    )

    # 3) Проставляем валидный category_id всем poll-ам,
    #    где он пустой или невалидный
    op.execute(
        """
        UPDATE polls
        SET category_id = (SELECT id FROM categories WHERE name = 'Default' LIMIT 1)
        WHERE category_id IS NULL
           OR category_id NOT IN (SELECT id FROM categories);
        """
    )

    # 4) Добавляем foreign key только если его ещё нет
    if not _fk_exists("polls", fk_name):
        op.create_foreign_key(
            fk_name,
            "polls",
            "categories",
            ["category_id"],
            ["id"],
        )


    op.alter_column("polls", "category_id", existing_type=sa.Integer(), nullable=False)


def downgrade() -> None:
    fk_name = "polls_category_id_fkey"

    # Снимаем FK если есть
    try:
        op.drop_constraint(fk_name, "polls", type_="foreignkey")
    except Exception:
        pass

    # Удаляем колонку если есть
    if _column_exists("polls", "category_id"):
        op.drop_column("polls", "category_id")

