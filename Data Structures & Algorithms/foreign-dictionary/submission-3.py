class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {c:set() for word in words for c in word}
        indegree = {c:0 for c in adj}

        for i in range(len(words)-1):
            w1 ,w2 = words[i], words[i+1]

            minlen = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1[:minlen] == w2[:minlen]:
                return ""


            for j in range(minlen):
                if w1[j]!=w2[j]:
                    if w2[j] not in adj[w1[j]]:
                        adj[w1[j]].add(w2[j])

                        indegree[w2[j]]+=1

                    break

        q = deque()

        for c in indegree:
            if indegree[c] == 0:
                q.append(c)


        res = []

        while q:
            c = q.popleft()

            res.append(c)

            for nb in adj[c]:
                indegree[nb] -= 1

                if indegree[nb] == 0 :
                    q.append(nb)

        if len(res) != len(indegree):
            return ""

        return "".join(res)
        