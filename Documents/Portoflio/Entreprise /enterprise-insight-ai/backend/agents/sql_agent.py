from backend.services.llm_service import llm_service
from backend.tools.sql_tool import execute_sql


class SQLAgent:

    async def ask(self, question: str):

        # Step 1: Convert question to SQL
        sql_prompt = f"""
You are an SQL expert.

Database Schema:

sales(
    id INTEGER,
    city TEXT,
    month TEXT,
    sales INTEGER
)

Rules:
- Return ONLY SQL.
- No explanation.
- No markdown.
- Only one SQL statement.

Question:
{question}
"""

        sql = await llm_service.ask(sql_prompt)

        sql = (
            sql.replace("```sql", "")
            .replace("```", "")
            .strip()
        )

        print(f"\nGenerated SQL:\n{sql}\n")

        # Step 2: Execute SQL
        data = execute_sql(sql)

        # Step 3: Explain results
        analysis_prompt = f"""
You are a business analyst.

User Question:
{question}

SQL Result:
{data}

Give a clear business explanation in simple English.
"""

        answer = await llm_service.ask(analysis_prompt)

        return {
            "sql": sql,
            "data": data,
            "answer": answer
        }


sql_agent = SQLAgent()