class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        target = Counter("balloon")

        countText = Counter(text)
        counter = len(text)

        for c in target:
            counter = min(counter, countText[c] // target[c])

        return counter    