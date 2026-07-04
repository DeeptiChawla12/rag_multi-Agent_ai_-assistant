from backend.services.llm_factory import LLMFactory


class LLMService:

    def __init__(self):
        self.llm = LLMFactory.get_llm()

    async def ask(self, question: str) -> str:
        response = await self.llm.ainvoke(question)
        return response.content


llm_service = LLMService()