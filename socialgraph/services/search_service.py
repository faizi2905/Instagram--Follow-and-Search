from dsa.trie import Trie


class SearchService:
    def __init__(self, graph):
        self.graph = graph
        self.trie = Trie()

    def index_users(self):
        # Add all usernames into Trie
        for user_id, user in self.graph.users.items():
            self.trie.insert(user.username, user_id)

    def search_users(self, prefix):
        user_ids = self.trie.search_prefix(prefix)
        return [self.graph.users[uid].username for uid in user_ids]
