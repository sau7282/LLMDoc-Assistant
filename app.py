import sys
import os
import ollama

from IPython.display import Markdown,display
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'Utils')))

from Utils.data_chuncking import recursive_text_splitter
from Utils.vector_store import lanceDBConnection
import PyPDF2
# split the text using the recursive character text splitter

# with open('lease.txt', 'r') as file:
#   text_data = file.read()
pdf_path = '/Users/saurabhkumar/Downloads/1A5A2487.pdf'
text_data = ""
with open(pdf_path, 'rb') as file:
    reader = PyPDF2.PdfReader(file)
    for page in reader.pages:
        text_data += page.extract_text()



chunks  = recursive_text_splitter(text_data, max_chunk_length=100, overlap=10)
print(f"Number of chunks: ",len(chunks))

# Createa and add table in the db

table = lanceDBConnection(chunks)

# Create a fts index before the hybrid seach

table.create_fts_index('text', replace=True)

# # retriver
question = 'what are skills'

# FTS Search
fts_result = table.search(question, query_type ='fts').limit(5).to_list()

fts_context = [r['text'] for r in fts_result]
# fts_context


print(fts_context)
# display(Markdown(fts_context[0]))
# print(fts_context[0])



# Prepare prompt for Ollama
prompt = f"Context: {fts_context[0]}\nQuestion: {question}\nAnswer:"

# Call Ollama LLM
response = ollama.chat(
    model="llama2",  # Change to your preferred model name
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
)

llm_answer = response['message']['content']
print("Ollama LLM Answer:", llm_answer)