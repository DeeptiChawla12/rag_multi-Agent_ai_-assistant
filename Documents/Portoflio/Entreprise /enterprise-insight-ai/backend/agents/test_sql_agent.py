import asyncio

from backend.agents.sql_agent import sql_agent


async def main():

    result = await sql_agent.ask(
        "Show Sydney sales"
    )

    print(result["sql"])
    print()
    print(result["data"])
    print()
    print(result["answer"])


asyncio.run(main())