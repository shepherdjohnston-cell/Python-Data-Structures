class TrieNode:
    def __init__(self):
        self.children = {}

        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word: str):
        current = self.root
        for c in word:
            if char not current.children:
                current.children[c] = TrieNode
            current = current.children[c]
        current.is_end_of_word = True

    def get_suggestions(self, string: str):
        current = self.root
        for c in string:
            if c not in current.children:
                return 
            current = current.children[c]
        
        suggestions = []
        self._find_all_words(current, string, suggestions)
        return suggestions


    def _find_all_words(self, node, current_word, suggestions):

        if node.is_end_of_word:
            suggestions.append(current_word)
        

        for c, n in node.children.items():
            self._find_all_words(n, current_word+c, suggestions)
        


        
