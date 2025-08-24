
import os


def flatten_folder(path: str):
    """Takes a path, and will return the file path of all contained files, including within sub-dir's"""
    for (root, dirs, files) in os.walk(path):
        for f in files:
            yield os.path.join(root, f)
        for d in dirs:
            flatten_folder(os.path.join(root, d))


def extract_doc_contents(text: str):
    """Extracts the contents between 2 <doc> tags"""
    contents = ""
    in_file = False
    for line in text.split('\n'):
        if line.startswith("</doc>"):
            yield contents.strip()
            in_file = False
            contents = ""
        if in_file:
            contents += line + "\n"
        if line.startswith("<doc"):
            in_file = True
        
            
def extract_text_recursive(root_dir: str):
    """Extracts all individual texts in every folder in the given dir"""
    for f in flatten_folder(root_dir):
        file = open(f, "r")
        text = file.read()
        for doc_contents in extract_doc_contents(text):
            yield doc_contents
        file.close()
        
        


