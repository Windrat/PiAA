def num(c) -> int:
    return ord(c) - ord('A')

class Node:
    def __init__(self, pattern_num: int, alph_size: int, parent, parrent_char):
        self.next = [None] * alph_size
        self.go = [None] * alph_size
        self.parent = parent
        self.sufflink = None
        self.up = None
        self.char_to_parent = parrent_char
        self.is_term = False
        self.leaf_pattern_number = pattern_num
        self.len_pat = 0

class Tree:
    def __init__(self, alph_size: int):
        self.alpha = alph_size
        self.nodes = [Node(0, alph_size, None, None)]
        self.root = self.nodes[0]

    def get_suff_link(self, v: Node) -> Node: 
        if v.sufflink == None:
            if v == self.root or v.parent == self.root:
                v.sufflink = self.root
            else:
                v.sufflink = self.go(self.get_suff_link(v.parent), v.char_to_parent)
        return v.sufflink

    def go(self, v: Node, c: str) -> Node:
        if v.go[num(c)] is None:
            if v.next[num(c)] is not None:
                v.go[num(c)] = v.next[num(c)]
            elif v == self.root:
                v.go[num(c)] = self.root
            else:
                v.go[num(c)] = self.go(self.get_suff_link(v), c)
        return v.go[num(c)]

    def get_term(self, v: Node) -> Node:
        if v.up is None:
            if self.get_suff_link(v).is_term:
                v.up = self.get_suff_link(v)
            elif self.get_suff_link(v) == self.root:
                v.up = self.root
            else:
                v.up = self.get_term(self.get_suff_link(v))
        return v.up

    def size(self) -> int:
        return len(self.nodes)
    
    def last(self) -> Node:
        return self.nodes[-1]

    def add_string(self, s: str, pattern_num: int):
        v = self.root
        for i in range(len(s)):
            ind = num(s[i])
            if v.next[ind] is None:
                self.nodes.append(Node(0, self.alpha, v, s[i]))
                v.next[ind] = self.last()
            v = v.next[ind]
        v.is_term = True
        v.leaf_pattern_number = pattern_num
        v.len_pat = len(s)


alpha = 26
text = input()
n = int(input())
t = Tree(alpha)
for i in range(n):
    t.add_string(input(), i + 1)
k = 0

v = t.root
i = 0
res = []
for i in range(len(text)):
    v = t.go(v, text[i])
    temp = v
    while temp != t.root:
        if temp.is_term:
            res.append([i - temp.len_pat + 2, temp.leaf_pattern_number])
        temp = t.get_term(temp)
res.sort()
for i in res:
    print(i[0], i[1])
