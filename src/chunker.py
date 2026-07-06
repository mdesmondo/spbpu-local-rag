import os
import re
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def clean_text(text: str) -> str:
    # убираем null-байты
    text = text.replace('\x00', '')
    # склеиваем слова, разорванные переносом строки с дефисом
    text = re.sub(r'-\n\s*', '', text)
    # заменяем переносы строк внутри предложений на пробелы
    text = re.sub(r'(?<!\n)\n(?!\n)', ' ', text)
    # убираем лишние множественные пробелы
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def load_and_chunk_documents(directory_path, chunk_size=700, chunk_overlap=150):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    processed_chunks = []

    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"Директория {directory_path} не найдена.")

    for file_name in os.listdir(directory_path):
        if file_name.endswith('.pdf'):
            file_path = os.path.join(directory_path, file_name)

            # используем PyMuPDFLoader
            loader = PyMuPDFLoader(file_path)
            pages = loader.load()

            for page in pages:
                page.page_content = clean_text(page.page_content)

            chunks = text_splitter.split_documents(pages)

            for idx, chunk in enumerate(chunks):
                page_num = chunk.metadata.get('page', 0) + 1

                processed_chunks.append({
                    "text": chunk.page_content,
                    "metadata": {
                        "source": file_name,
                        "page_number": page_num,
                        "chunk_index": idx
                    }
                })
    return processed_chunks