from collections import defaultdict


class Twitter:

    def __init__(self):
        self.counter = 0
        self.posts = {}
        self.users = defaultdict(list)
        self.followings = defaultdict(set)

    def postTweet(self, userId, tweetId):
        self.counter += 1
        order = self.counter
        self.posts[order] = tweetId
        self.users[userId].append(order)

    def getNewsFeed(self, userId):
        feed_users = {userId} | self.followings[userId]

        orders = []
        for uid in feed_users:
            orders.extend(self.users[uid])

        orders.sort(reverse=True)
        return [self.posts[order] for order in orders[:10]]

    def follow(self, followerId, followeeId):
        if followerId == followeeId:
            return
        self.followings[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        self.followings[followerId].discard(followeeId)