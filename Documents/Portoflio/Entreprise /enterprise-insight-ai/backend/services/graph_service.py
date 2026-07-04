from backend.graph.enterprise_graph import enterprise_graph


class GraphService:

    async def chat(self, question: str):

        result = await enterprise_graph.ainvoke(
            {
                "question": question,
                "agent": "",
                "answer": ""
            }
        )

        return result


graph_service = GraphService()