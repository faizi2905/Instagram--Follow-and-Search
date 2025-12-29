from dsa.graph import SocialGraph
from services.follow_service import FollowService
from services.search_service import SearchService


def main():
    graph = SocialGraph()
    follow_service = FollowService(graph)

    graph.add_user(1, "faiz")
    graph.add_user(2, "ajay")
    graph.add_user(3, "vimal")

    follow_service.follow(1, 2)
    follow_service.follow(1, 3)
    follow_service.follow(2, 3)

    print("Followers of vimal:")
    for uid in follow_service.get_followers(3):
        print("-", graph.users[uid].username)

    search_service = SearchService(graph)
    search_service.index_users()
    
    print("\n🔍 Search results for 'fa':")
    results = search_service.search_users("fa")
    for name in results:
        print("-", name)


if __name__ == "__main__":
    main()