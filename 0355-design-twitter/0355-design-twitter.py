import heapq
from collections import defaultdict

class Twitter(object):

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId, tweetId):
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId):
        heap = []

        users = self.following[userId] | {userId}

        for user in users:
            tweets = self.tweets[user]

            if tweets:
                idx = len(tweets) - 1
                time, tweetId = tweets[idx]

                heapq.heappush(heap, (-time, tweetId, user, idx))

        res = []

        while heap and len(res) < 10:
            time, tweetId, user, idx = heapq.heappop(heap)

            res.append(tweetId)

            if idx > 0:
                idx -= 1
                time, tweetId = self.tweets[user][idx]

                heapq.heappush(heap, (-time, tweetId, user, idx))

        return res

    def follow(self, followerId, followeeId):
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        self.following[followerId].discard(followeeId)