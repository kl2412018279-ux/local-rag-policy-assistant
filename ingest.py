import os
from rag_core import DOCS_FOLDER, SUPPORTED, add_file, count

for filename in os.listdir(DOCS_FOLDER):
    if filename.lower().endswith(SUPPORTED):
        n = add_file(os.path.join(DOCS_FOLDER, filename))
        print(f"Added {n} chunks from {filename}")

print("Done! Total chunks in database:", count())