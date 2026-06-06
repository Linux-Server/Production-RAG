import tempfile
import warnings
import os
from pathlib import Path

current_path = Path.cwd()
print(f"Current working directory: {current_path}")
warnings.filterwarnings(
    "ignore",
    message=".*langchain-community.*sunset.*",
    category=DeprecationWarning
)

from langchain_community.document_loaders import TextLoader



def load_text_file():
    with tempfile.NamedTemporaryFile(delete=False, mode='w', suffix='.txt', dir=current_path) as tmp_file:
        tmp_file.write("This is a sample text file for testing the TextLoader.")       
        print(f"Temporary file created at: {tmp_file.name}")

    try:
        loader = TextLoader(tmp_file.name)
        documents = loader.load()
        for doc in documents:
            print(doc.page_content)
    finally:
        print("Done to finally")
        os.remove(tmp_file.name)

if __name__ == "__main__":
    load_text_file()

