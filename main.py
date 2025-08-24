import os
from dotenv import load_dotenv

from file_handler import extract_text_recursive
from node import Node

load_dotenv()

# Root dir contains folders, each folder containing many wikipedia pages
root_dir = os.environ["WIKI_TEXT_DIR"]
root_node = Node(None, None)



def digest_sentence(text: str, tree_depth: int):
    words = text.split(" ")
    
    # Initial iter (guarantee'd 1 iter)
    chain = [None for _ in range(max(tree_depth - len(words), 0))]
    chain += words[0:tree_depth]
    # print(f"0: {chain}")
    root_node.create_chain(chain)

    # After first iter
    for i in range(1, len(words) - (tree_depth - 1)):
        chain = words[i:i+tree_depth]
        # print(f"{i}: {chain}")
        root_node.create_chain(chain)

    # input(f"\n{root_node.print_node_tree()}")


def build_tree(text: str, tree_depth: int):
    for line in text.split('\n'):
        for sentence in line.split(". "):
            digest_sentence(sentence, tree_depth)
        

def main():
    print("Running...")
    i = 0
    for text in extract_text_recursive(root_dir):
        build_tree(text, 3)
        i += 1
        print(f"- Completed {i} files: Seen {root_node.count_unique} words")

        if i % 100 == 0: break

    root_node.dump_to_file(f"NodesAt{i}.txt")
        






if __name__ == "__main__":
    main()

