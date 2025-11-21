from collections import deque

givenwords = input().split()

wordstack = deque()

for i in givenwords:
    wordstack.append(i)

wordstack.reverse()
print(wordstack)
wordstack.reverse()

for w in wordstack:
    if ("a" in w.lower()):
        print(w)
