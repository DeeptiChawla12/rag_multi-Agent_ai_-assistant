from backend.tools.sql_tool import execute_sql

query = """
SELECT * FROM sales;
"""

result = execute_sql(query)

print(result)