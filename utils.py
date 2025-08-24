import os
from langchain_community.document_loaders import YoutubeLoader
from langchain_community.document_loaders import WebBaseLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains.summarize import load_summarize_chain
from langchain.prompts import PromptTemplate


llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

def load_youtube(url : str):
    loader = YoutubeLoader.from_youtube_url(url, add_video_info=False)
    docs = loader.load()
    return docs

def load_webpage(url : str):
    loader = WebBaseLoader(url)
    docs = loader.load()
    return docs

def summarize_docs(docs):
    summary_prompt = PromptTemplate(
    template="""
    You are a helpful assistant.
    Please summarize the following content into approximately 500 words.
    Keep it clear, structured, and comprehensive.

    Content:
    {text}
    """,
    input_variables=["text"]
    )
    chain = load_summarize_chain(llm , chain_type = 'stuff', prompt=summary_prompt)
    summary = chain.run(docs)
    return summary


def summarize_url(url: str):
    if "youtube.com" in url or "youtu.be" in url:
        docs = load_youtube(url)
    else:
        docs = load_webpage(url)

    return summarize_docs(docs)



