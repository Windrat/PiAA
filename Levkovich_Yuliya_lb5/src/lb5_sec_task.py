def num(c) -> int:
    return ord(c) - ord('A')

class Node:
    def __init__(self, alph_size: int, parent, parrent_char):
        self.next = [None] * alph_size
        self.go = [None] * alph_size
        self.parent = parent
        self.sufflink = None
        self.up = None
        self.char_to_parent = parrent_char
        self.is_term = False

        self.len_pat = 0
        self.sdvig = []

class Tree:
    def __init__(self, alph_size: int):
        self.alpha = alph_size
        self.nodes = [Node(alph_size, None, None)]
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
                v.up = self.get_term(self.getSuffLink(v))
        return v.up

    def size(self) -> int:
        return len(self.nodes)
    
    def last(self) -> Node:
        return self.nodes[-1]

    def add_string(self, s: str, sdvig: int):
        v = self.root
        for i in range(len(s)):
            ind = num(s[i])
            if v.next[ind] is None:
                self.nodes.append(Node(self.alpha, v, s[i]))
                v.next[ind] = self.last()
            v = v.next[ind]
        v.is_term = True
        v.sdvig.append(sdvig)
        v.len_pat = len(s)


text = input()
pattern = input()
joker = input()

parts = []
cur = ""
for i, char in enumerate(pattern):
    if char == joker:
        if cur:
            parts.append((cur, i - len(cur)))
            cur = ""
    else:
        cur += char

if cur:
    parts.append((cur, len(pattern) - len(cur)))

alpha = 26
t = Tree(alpha)
for sub_pattern, sdvig in parts:
    t.add_string(sub_pattern, sdvig)

v = t.root
counts = [0] * len(text)
for i in range(len(text)):
    v = t.go(v, text[i])
    temp = v

    if not temp.is_term:
        temp = t.get_term(temp)

    while temp != t.root:
        for sdvig in temp.sdvig:
            start_pos = i - temp.len_pat + 1 - sdvig
            if 0 <= start_pos <= len(text) - len(pattern):
                counts[start_pos] += 1
        temp = t.get_term(temp)

all_part = len(parts)
for i in range(len(text) - len(pattern) + 1):
    if counts[i] == all_part:
        print(i + 1)


