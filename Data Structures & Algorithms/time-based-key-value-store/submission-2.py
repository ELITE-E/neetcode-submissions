class TimeMap:
    def __init__(self):
        self.keyStore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # if key not in self.keyStore:
        #     self.keyStore[key] = {}
        # if timestamp not in self.keyStore[key]:
        #     self.keyStore[key][timestamp] = []
        # self.keyStore[key][timestamp].append(value)
        if key not in self.keyStore:
            self.keyStore[key] = []
        self.keyStore[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        # if key not in self.keyStore:
        #     return ""
        # seen = -1

        # for time in self.keyStore[key]:
        #     if time <= timestamp:
        #         seen = max(seen, time)
        # return "" if seen == -1 else self.keyStore[key][seen][-1]

        res,vals = "" ,self.keyStore.get(key,[])
        l,r = 0 ,len(vals) - 1

        while l <= r:
            m = (l+r) // 2

            if vals[m][1] <= timestamp:
                res = vals[m][0]
                l = m + 1
            else:
                r = m-1
        return res

# This isn't just an abstract math puzzle—it is a scaled-down version of real engineering systems used at companies like Google, Netflix, and financial exchanges. 
#Think about how a stock price tracker or a user profile history works.
# If a user changes their username or status three times over two years, 
#and you want to know what their status was on a specific date last year, 
#you need a database that understands time travel.

# Summary of the Challenge
# The question is asking me to build a system that can:

# Store a history of values for any given word (key), where time always moves forward (strictly increasing timestamps).

# Look up a word at a specific point in time, and if that exact timestamp doesn't exist, smartly find the closest previous timestamp without going into the future.
