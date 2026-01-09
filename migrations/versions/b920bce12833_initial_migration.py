"""initial migration

Revision ID: b920bce12833
Revises:
Create Date: 2026-01-04 19:22:53.045309

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision = 'b920bce12833'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Проверяем, существует ли таблица categories, и создаем её только если не существует
    op.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER NOT NULL AUTO_INCREMENT,
            name VARCHAR(100) NOT NULL,
            PRIMARY KEY (id)
        )
    """)


    with op.batch_alter_table('questions') as batch_op:
        try:
            batch_op.drop_constraint('questions_ibfk_1', type_='foreignkey')
        except Exception:
            pass


    with op.batch_alter_table('questions') as batch_op:
        batch_op.alter_column('category_id', existing_type=sa.Integer(), nullable=True)

    # Создайте новый внешний ключ
    with op.batch_alter_table('questions') as batch_op:
        try:
            batch_op.create_foreign_key('questions_category_id_fkey', 'categories', ['category_id'], ['id'])
        except Exception:
            pass


def downgrade():

    with op.batch_alter_table('questions') as batch_op:
        batch_op.drop_constraint('questions_category_id_fkey', type_='foreignkey')

    op.drop_table('categories')
