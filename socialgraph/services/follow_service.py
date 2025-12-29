class FollowService:
    def __init__(self,graph):
        self.graph = graph

    def follow(self,follower_id, followee_id):
        if followee_id not in self.graph.users or followee_id not in self.graph.users:
            raise ValueError("Invalid user")
        
        follower = self.graph.users[follower_id]
        followee = self.graph.users[followee_id]

        if followee_id in follower.following:
            return
        
        follower.following.add(followee_id)
        followee.followers.add(follower_id)

    def unfollowe(self, follower_id, followee_id):
        follower = self.graph.users[follower_id]
        followee = self.graph.users[followee_id]

        follower.following.discard(followee_id)
        followee.followers.discard(follower_id)

    def get_followers(self,user_id):
        return self.graph.users[user_id].followers
    
    def get_following(self, user_id):
        return self.graph.users[user_id].following