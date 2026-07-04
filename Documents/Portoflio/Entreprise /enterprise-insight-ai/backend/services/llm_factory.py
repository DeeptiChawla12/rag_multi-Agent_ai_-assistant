from langchain_openai import ChatOpenAI, AzureChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

from backend.config.settings import settings


class LLMFactory:

    @staticmethod
    def get_llm():

        provider = settings.LLM_PROVIDER.lower()

        if provider == "gemini":
            return ChatGoogleGenerativeAI(
                model="gemini-2.5-flash",
                google_api_key=settings.GOOGLE_API_KEY,
                temperature=0,
            )

        elif provider == "azure":
            return AzureChatOpenAI(
                azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
                azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT,
                api_key=settings.AZURE_OPENAI_API_KEY,
                api_version=settings.AZURE_OPENAI_API_VERSION,
                temperature=0,
            )

        else:
            return ChatOpenAI(
                model="gpt-4.1",
                api_key=settings.OPENAI_API_KEY,
                temperature=0,
            )