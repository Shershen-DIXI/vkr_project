import fitz  # PyMuPDF
import os
import json
import re

def extract_and_chunk_pdf(pdf_path, output_dir, chunk_size=800, overlap=150):
    # Открываем PDF
    doc = fitz.open(pdf_path)
    full_text = ""
    
    # Извлекаем текст со всех страниц
    for page in doc:
        full_text += page.get_text() + "\n"
    
    # Очищаем текст от лишних пробелов и переносов
    full_text = re.sub(r'\s+', ' ', full_text)
    
    # Нарезаем на чанки с перекрытием
    chunks = []
    for i in range(0, len(full_text), chunk_size - overlap):
        chunk = full_text[i:i + chunk_size]
        if chunk.strip():
            chunks.append({
                "source": os.path.basename(pdf_path),
                "chunk_id": len(chunks),
                "text": chunk.strip()
            })
            
    # Сохраняем в JSONL (один JSON на строку)
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, f"{os.path.basename(pdf_path).split('.')[0]}_chunks.jsonl")
    
    with open(output_file, 'w', encoding='utf-8') as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + '\n')
            
    print(f"Готово: {output_file} | Чанков: {len(chunks)}")

if __name__ == "__main__":
    # Укажите пути к вашим PDF и папке для сохранения
    raw_pdf_dir = "data/raw/pdf"
    processed_dir = "data/processed/text_chunks"
    
    # Проходим по всем PDF в папке
    if os.path.exists(raw_pdf_dir):
        for filename in os.listdir(raw_pdf_dir):
            if filename.lower().endswith('.pdf'):
                pdf_path = os.path.join(raw_pdf_dir, filename)
                extract_and_chunk_pdf(pdf_path, processed_dir)
    else:
        print(f"Папка {raw_pdf_dir} не найдена. Создайте её и положите туда PDF.")