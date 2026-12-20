class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res= 0

        l = 0
        maxf = 0
        for r in range(len(s)):
            count[s[r]] = 1+count.get(s[r],0)
            maxf = max(maxf,count[s[r]])

            while (r - l + 1) - maxf > k:
                count[s[l]] -=1
                l += 1
            res = max(res, r - l + 1)
        return res


# That line count.get(s[r], 0) safely checks how many times the character at index r has been seen so far—returning 0 if it hasn't been added to the count dictionary yet.
# Step-by-Step Breakdown

# • s[r]: Grabs a single character from string s at index r (commonly a right pointer in a sliding window loop).
# • count: A dictionary storing character frequencies (e.g., {'a': 2, 'b': 1}).
# • .get(s[r], 0): Looks up the character s[r] in count:
# 	• If found: Returns its current count.
# 	• If missing: Returns 0 instead of crashing with a KeyError.

# How the Four Lines Work Inside the Frame
# while (r - l + 1) - maxf > k: (The Paint Check)

# r - l + 1 is the total number of tiles inside your wooden frame.

# maxf is the count of the most common tile inside the frame (the ones you don't need to paint over).

# Subtracting them gives you the number of mismatched tiles you'd have to paint.

# If you need more paint cans than you actually own (> k), the frame is too wide and greedy.

# count[s[l]] -= 1 (Forgetting the Left Tile)

# Since the frame is about to slide past the leftmost tile (s[l]), you erase that tile from your tally sheet.

# l += 1 (Pulling the Left Edge In)

# You slide the left edge of your wooden frame one tile to the right, shrinking the stretch until the remaining mismatched tiles can all be covered with your k cans of paint.

# res = max(res, r - l + 1) (Measuring Your Best Stretch)

# Once your frame is valid again (everything inside can be painted to match using at most k cans), you measure the frame's width (r - l + 1). If it's the longest stretch you've found so far, you write it down as your new record (res).
