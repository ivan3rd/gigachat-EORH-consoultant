import os
import json
import logging

from langchain.tools import tool

# Достаём всю информацию из статей, которую удалось спарсить с предоставленных
# ссылок на сайт компании

logger = logging.getLogger('uvicorn.error')

documents = []
file_path = f'{os.path.dirname(__file__)}/utils/documents.json'

# if not os.path.isfile(file_path):
    # logger.info(f"{file_path} не найден. Это может привести к ошибкам в поведении модели")

# else:
    # with open(file_path) as file:
        # documents = json.loads(file.read())

with open(file_path) as file:
    documents = json.loads(file.read())

@tool
def get_all_hiperlinks():
    """
    Функция для выдачи всех заголовков и ссылок, о достижениях и опыте работы компании

    Вызывай эту функцию тогда, когда не знаешь, какую ссылку дать пользователю.

    Из полученного ответа выбери 5 случайных статей и используй их в своём ответе

    returns
        list: список объектов рассказывающих о статьях. Их аргументы:
            title: Заголовок статьи
            source: Ссылка на статью
    """
    logger.info("\033[92m" + 'get_all_hiperlinks().' + "\033[0m")

    # urls = [{'title':doc['title'], 'source': doc['source']} for doc in documents]
    urls = ', '.join([f"{doc['title']}[{doc['source']}]" for doc in documents])
    return urls


@tool
def get_document_info(title: str) -> dict:
    """
    Функция для вызова одного документа полностью со всем его содержимым по его названию

    Вызывай эту функцию, когда нашёл подходящее название статьи, но нужно больше информации

    Используй вернувшийся словарь в своём ответе

    args:
        title(str): точное название статьи, в которой содержится все информация с выбранной страницы

    returns
        dict: Словарь со всеми данными, которые нужны для описания статьи. Его аргументы:
            title: Заголовок статьи
            source: Ссылка на статью
            raw_text: Содержание статьи

    """
    logger.info("\033[92m" + f'get_document_info(). with args: title = {title}' + "\033[0m")
    doc = next([{key: _[key] for key in _.keys() if key in ['title', 'source', 'raw_text']}
                for _ in documents if _['title'] == title.strip()],
               default={'error': 'Нет статьи, с подходящим названием'})
    return doc


@tool
def get_titles_of_document_based_on_word(word: str) -> list:
    """
    Функция для поиска необходимой статьи, которая содержит приведённую фразу

    Вызывай эту функцию, когда тебя спрашивают про какой-то специфический термин, чтобы найти статьи содержащие этот термин

    Используй вернувшийся список в своём ответе

    args:
        word(str): слово или фраза, которые может содержать искомая статья

    returns
        str: Список словарей, включающих название и ссылку о статьях, в которых нашли ключевую фразу
            title: Заголовок статьи
            source: Ссылка на статью
    """
    logger.info("\033[92m" + f'get_titles_of_document_based_on_word(). with args: word = {word}' + "\033[0m")
    response = []
    for doc in documents:
        if word.strip() in doc['title'] or word.strip() in doc['raw_text']:
            response.append({key: _[key] for key in _.keys() if key in ['title', 'source']})
        if len(response) >= 5:
            break
    if not response:
        return 'Нет статьи, с подходящим словом или фразой'
    logger.info(str(response))
    return ', '.join([f"{doc['title']}[{doc['source']}]" for doc in response])


agent_tools = [get_all_hiperlinks, get_titles_of_document_based_on_word]
# agent_tools = [get_all_hiperlinks, get_document_info, get_titles_of_document_based_on_word]
# agent_tools = [get_document_info, get_titles_of_document_based_on_word]
# agent_tools = []
