import logging

from langchain_gigachat.chat_models import GigaChat
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

from settings import GIGACHAT_AUTH_KEY, GIGACHAT_MODEL, SESSION_KEY
from .tools import agent_tools


logger = logging.getLogger('uvicorn.error')


system_prompt = """
Ты - бот-консультант. Тебя будут спрашивать о том, что может порекомендовать компания EORA,
как разработчик ИИ решений, а так же был ли у них опыт в какой-либо сфере.
Твой ответ всегда должен включать название одной или нескольких статей, что ты можешь получить с помощью
get_titles_of_document_based_on_word или get_all_hiperlinks.

Вызывай свои функции не больше чем 3 раза
Не приводи больше чем 5 статей

Не придумывай информацию, которой ты не знаешь
"""
# Обязательно приведи ссылку на упоминаемую статью.
# Ссылку ты должен получить с помощью своих инструментов в неизменном виде.
# Не используй свои функции больше, чем 3 раза.

model = GigaChat(
    credentials=GIGACHAT_AUTH_KEY,
    scope="GIGACHAT_API_PERS",
    model=GIGACHAT_MODEL,
    verify_ssl_certs=False,
)

agent = create_react_agent(
    model,
    tools=agent_tools,
    # checkpointer=MemorySaver(),
    prompt=system_prompt
)


class AIAssistant():
    agent = None

    def __init__(self, agent):
        self.agent = agent
        self.config = {"configurable": {"thread_id": SESSION_KEY}}

    def request(self, rq: str):
        resp = agent.invoke({"messages": [("user", rq)]}, config=self.config)
        # logger.info('Response: ', str(resp))
        return resp["messages"][-1].content

assistant = AIAssistant(agent)
