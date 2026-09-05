class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        unique_chars = {c for w in words for c in w}
        adj = {c: [] for c in unique_chars}
        indeg = {c: 0 for c in unique_chars}
        for i in range(len(words)-1):
            w1=words[i]
            w2=words[i+1]
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            for char1, char2 in zip(w1, w2):
                if char1 != char2:
                    adj[char1].append(char2)
                    indeg[char2] += 1
                    break
        q = deque([c for c, count in indeg.items() if count == 0])
        order = []
        
        while q:
            u = q.popleft() 
            order.append(u)
            for v in adj[u]: 
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
                    
        return "".join(order) if len(order) == len(unique_chars) else ""
                

