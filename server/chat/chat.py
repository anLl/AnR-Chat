import os
from typing import Optional
from dotenv import load_dotenv

from fastapi import Body, HTTPException
from langchain_community.chat_models import ChatZhipuAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from loguru import logger

load_dotenv()
def chat(query: str = Body("", description='用户的输入'),
         model_name: str = Body("glm-4.5", description='模型名称'),
         temperature: float = Body(0.8, description='模型参数,采样温度'),
         max_tokens: Optional[int] = Body(None, description='模型参数,最大输入tokens数')):
    """

    :param query: 用户的输入
    :param model_name: 模型名称
    :param temperature: 模型参数,采样温度
    :param max_tokens: 模型参数,最大输入tokens数
    :return:
    """
    logger.info('Received query: {}', query)
    logger.info('model name: {}', model_name)
    logger.info('temperature: {}', temperature)
    logger.info('max_tokens: {}', max_tokens)

    try:
        template = """{query}"""
        prompt = PromptTemplate.from_template(template)
        logger.info('Prompt: {}', prompt)
        llm = ChatZhipuAI(
            model=model_name,
            api_key=os.getenv("ZAI_PUBLIC_API_KEY")
        )
        logger.info('LLM: {}', llm)
        chain = prompt | llm | StrOutputParser()
        response = chain.invoke({"query": query})
        logger.debug('LLM Response: {}', response)
        if response is None:
            raise ValueError('Received null response from LLM')
        return {"LLM Response": response}
    except ValueError as ve:
        logger.error('ValueError: {}'.format(ve))
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as ex:
        raise HTTPException(status_code=500, detail="Internal Server Error: " + str(ex))
