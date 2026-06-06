from langchain_chroma import Chroma
import os
from dotenv import load_dotenv  
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_openai.embeddings import OpenAIEmbeddings

load_dotenv()       

vectorstore = Chroma(collection_name="test_collection",  chroma_cloud_api_key=os.getenv("CHROMA_API_KEY"),  
  tenant=os.getenv("CHROMA_TENANT"),
  database=os.getenv("CHROMA_DATABASE") )

retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 2})
model = init_chat_model(model="gpt-5-nano", temperature=0)

prompt = ChatPromptTemplate.from_template("""
Answer the question based on the following context : 
{context}
Question : {question}
Answer:                                         
Make sure to use only the above context to answer the question. If you don't know the answer, say you don't know and dont mention about the context you have.                                          
""")

def format_docs(docs):
    return "\n".join([doc.page_content for doc in docs])

## create s RAG chain
rag_chain =  (
    {"context": retriever|format_docs, "question": RunnablePassthrough()}
    |prompt
    |model
    |StrOutputParser()
)


print(rag_chain.invoke("Tell me about Harry"))