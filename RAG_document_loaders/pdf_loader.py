from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)


#PDFlumberloader (pdfs with tables)
#UnstructuredPDFLoader (pdfs with images)  
#PyMuPDFloader (needs layout and image data)

#refer langchain documentation for more details on the different pdf loaders and their use cases.