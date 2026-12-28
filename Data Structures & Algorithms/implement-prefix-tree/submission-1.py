class PrefixTree:

    def __init__(self):
        self.is_word = False
        self.children = {}
        self.freq = 0

    
    def insert(self, word: str) -> None:
        node = self

        for char in word:
			# we go word by word	
            if char not in node.children:
                # create a new trie node
                node.children[char] = PrefixTree()


			# proceed the node
            node = node.children[char] # we move to the next node
            node.freq += 1
        
        node.is_word = True

    def search(self, word: str) -> bool:
        node = self
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_word

    def startsWith(self, prefix: str) -> bool:
        node = self
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

        
        