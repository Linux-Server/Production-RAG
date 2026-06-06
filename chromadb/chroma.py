import chromadb
from dotenv import load_dotenv
import os  


load_dotenv()

client = chromadb.CloudClient(
  api_key=os.getenv("CHROMA_API_KEY"),
  tenant=os.getenv("CHROMA_TENANT"),
  database=os.getenv("CHROMA_DATABASE")     
)



collection = client.get_collection(name="test_collection")

documents  = [{
    "id": "1",
    "text": "Hardware development is the process of designing, creating, testing, and maintaining physical components of a computer system. It involves the use of various tools and technologies to create hardware that meets the needs of users. The hardware development lifecycle typically includes stages such as requirements gathering, design, prototyping, testing, and manufacturing."
},
{
    "id": "2",
    "text": "Software development is the process of designing, creating, testing, and maintaining software applications. It involves a variety of programming languages, tools, and methodologies to create software that meets the needs of users. The software development lifecycle typically includes stages such as requirements gathering, design, coding, testing, deployment, and maintenance."
},
{
    "id": "3",
    "text": "Harry Potter is a series of fantasy novels written by British author J.K. Rowling. The series follows the life and adventures of a young wizard named Harry Potter, along with his friends Hermione Granger and Ron Weasley, as they attend Hogwarts School of Witchcraft and Wizardry. The main story arc concerns Harry's struggle against the dark wizard Lord Voldemort, who aims to become immortal and conquer the wizarding world."
}]

for doc in documents:
    collection.update(
        ids=doc["id"],
        documents=doc["text"],
        metadatas={"topic": "Dev" if "development" in doc["text"] else "Fiction"}
    )



