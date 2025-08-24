class Node:
    def __init__(self, content: str | None, parent: "Node | None"):
        self.content = content
        self.parent = parent
        self.count = 0
        self.children: list["Node"] = []


    def find_child(self, content: str) -> "Node | None":
        for child in self.children:
            if child.content == content:
                return child
        return None
    

    def find_or_create_child_if_not_exists(self, content: str) -> "Node":
        child_maybe = self.find_child(content)
        if child_maybe: return child_maybe

        self.children.append(Node(content, self))
        return self.children[-1]


    def get_node(self, content_chain: list[str]) -> "Node | None":
        if content_chain.count <= 0: return None
        if content_chain.count == 1 and content_chain[0] == self.content:
            return self
        
        for child in self.children:
            if child.content == content_chain[0]:
                return child.get_node(content_chain[1:])
        return None


    def create_chain(self, content_chain: list[str]):
        if len(content_chain) <= 0: 
            self.count += 1
            return
        
        # Handle null backfill
        if content_chain[0] == None:
            return self.create_chain(content_chain[1:])
        
        self.count += 1
        self.find_or_create_child_if_not_exists(content_chain[0]).create_chain(content_chain[1:])

    
    def sort_children(self):
        self.children.sort(key=lambda x: x.content)
        for child in self.children:
            child.sort_children()

    
    def count_unique(self) -> int:
        count = len(self.children)
        for child in self.children:
            count += child.count_unique()
        return count


    def print_node_tree(self) -> str:
        self.sort_children()
        print_string = f"{self.content}\n"
        for child in self.children:
            print_string += child.__recursive_print__()
        return print_string.strip()


    def __recursive_print__(self, depth: int = 1) -> str: 
        print_string = f"{" " * depth * 2}{self.content}\t| {self.count}\n"
        for child in self.children:
            print_string += child.__recursive_print__(depth + 1)
        return print_string
    

    def dump_to_file(self, filename: str):
        f = open(filename, "w")
        f.write(self.print_node_tree())
        f.close()





