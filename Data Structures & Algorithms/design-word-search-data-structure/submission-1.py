class Trie:
    def __init__(self):
        self.children = {}
        self.is_word = False

class WordDictionary:

    def __init__(self):
        self.root = Trie()
        

    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                # make it
                node.children[char] = Trie()
            
            # move the node
            node = node.children[char]
        
        node.is_word = True
        

    def search(self, word: str) -> bool:
        # we need a dfs due to wwild card matching
        def dfs(start_idx, root):
            node = root

            for i in range(start_idx, len(word)): # looping over character normally is wrong, cause it will go word by word every time, we need to start from the part where dfs starts from
                char = word[i]
                if char == ".":
                    # go over children of the current node
                    for child in node.children.values():
                        dfs_res = dfs(i+1, child)

                        if dfs_res:
                            return True
                    
                    return False # none of the paths found anything useful here

                else:
                    # the normal traversal
                    if not char in node.children:
                        return False # normal search
                    node = node.children[char]

            # this is if we hit the end of the word or a path and if its a matched word, else we return false since is_word is false by default
            return node.is_word

        return dfs(0, self.root)


        
