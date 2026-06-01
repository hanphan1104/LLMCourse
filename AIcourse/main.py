from langchain_community.document_loaders import DirectoryLoader, UnstructuredFileLoader, PyMuPDFLoader

loader = DirectoryLoader(
    path = "./data",
    glob="**/*.pdf",
    loader_cls=PyMuPDFLoader,
    show_progress=True,
    use_multithreading=True
)

docs = loader.load()
print(docs)