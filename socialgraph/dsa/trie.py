class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.user_ids = set()

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, username, user_id):
        node = self.root

        for ch in username.lower():
            if ch not in node.children:
                node.children[ch] = TrieNode()

            node = node.children[ch]

        node.is_end = True
        node.user_ids.add(user_id)

    def search_prefix(self,prefix):
        node = self.root

        for ch in prefix.lower():
            if ch not in node.children:
                return set()
            
            node = node.children[ch]
            results = set()
            self._dfs(node, results)
            return results
        
    def _dfs(self, node, results):
        if node.is_end:
            results.update(node.user_ids)

        for child in node.children.values():
            self._dfs(child, results)