import os
import tempfile
from pathlib import Path
from langchain_community.document_loaders import ( 
    TextLoader,
    WebBaseLoader,
    DirectoryLoader,
    PyPDFLoader
      )
from bs4 import BeautifulSoup

from dotenv import load_dotenv

load_dotenv()

def load_text_file():

    # create a temporary text file for demo
    with tempfile.NamedTemporaryFile(delete=False, suffix='.txt') as temp_file:
        temp_file.write(b"Hello, this is a sample text file. \nThis file is used to demonstrate the TextLoader in Langchain")
        temp_file_path = temp_file.name

    try:

        # Load the text file using TextLoader
        loader = TextLoader(temp_file_path)
        documents = loader.load()

        #print the loaded documents
        for doc in documents:
            print("document content")
            print(doc)
            print("document page content")
            print(doc.page_content)

    finally:

        # clean up the temporary file
        os.remove(temp_file_path)

def pdf_loader(pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    print(f"Loaded {len(documents)} documents from PDF file: {pdf_path}")
    # for i, doc in enumerate(documents):
    #     print(f"Document {i + 1} Content Preview: {doc.page_content[:1000]}")
    #     print(f"Metadata: {doc.metadata}")

if __name__ == "__main__":
    # load_text_file()
    pdf_loader("./docs/pdfReport.pdf")