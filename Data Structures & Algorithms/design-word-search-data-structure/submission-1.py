
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()  

    def addWord(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]

        curr.end = True

    def search(self, word: str) -> bool:
        curr = self.root
        return self.searchRec(curr, word)
    
    def searchRec(self, root: TrieNode, word: str) -> bool:

        curr = root

        for index, c in enumerate(word):
            if c!= "." and c not in curr.children:
                return False
            elif c in curr.children:
                curr = curr.children[c]
            else:
                children = curr.children
                for child, node in children.items():
                    if self.searchRec(node, word[index+1:]):
                        return True
                return False

        return curr.end 





