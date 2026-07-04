from sqlalchemy import text
from backend.database.connection import engine


def execute_sql(query: str):
    """
    Execute SQL query and return results as a list of dictionaries.
    """
    with engine.connect() as conn:
        result = conn.execute(text(query))

        return [
            dict(row._mapping)
            for row in result
        ]