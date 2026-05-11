

def num(c) -> int:
    return ord(c) - ord('A')

class Node:
    def __init__(self, alph_size: int, parent=None, parent_char=None):
        self.next = [None] * alph_size
        self.go = [None] * alph_size
        self.parent = parent
        self.char_to_parent = parent_char
        self.sufflink = None
        self.up = None
        self.is_term = False
        self.sdvigs = [] 
        self.len_pat = 0

class Tree:
    def __init__(self, alph_size: int):
        self.alpha = alph_size
        self.root = Node(alph_size)

    def get_suff_link(self, v: Node) -> Node:
        if v.sufflink is None:
            if v == self.root or v.parent == self.root:
                v.sufflink = self.root
            else:
                v.sufflink = self.go(self.get_suff_link(v.parent), v.char_to_parent)
        return v.sufflink

    def go(self, v: Node, c: str) -> Node:
        idx = num(c)
        if v.go[idx] is None:
            if v.next[idx] is not None:
                v.go[idx] = v.next[idx]
            elif v == self.root:
                v.go[idx] = self.root
            else:
                v.go[idx] = self.go(self.get_suff_link(v), c)
        return v.go[idx]

    def get_term(self, v: Node) -> Node:
        if v.up is None:
            link = self.get_suff_link(v)
            if link == self.root:
                v.up = self.root
            elif link.is_term:
                v.up = link
            else:
                v.up = self.get_term(link)
        return v.up

    def add_string(self, s: str, offset: int):
        v = self.root
        for char in s:
            idx = num(char)
            if v.next[idx] is None:
                v.next[idx] = Node(self.alpha, v, char)
            v = v.next[idx]
        v.is_term = True
        v.sdvigs.append(offset)
        v.len_pat = len(s)



text = input()
pattern = input()
joker = input()
zapr_char = input()

parts = []
joker_sdvig = []
cur = ""
for i, char in enumerate(pattern):
    if char == joker:
        joker_sdvig.append(i)
        if cur:
            parts.append((cur, i - len(cur)))
            cur = ""
    else:
        cur += char

if cur:
    parts.append((cur, len(pattern) - len(cur)))

t = Tree(26)
for sub_p, offset in parts:
    t.add_string(sub_p, offset)

counts = [0] * len(text)
v = t.root
for i in range(len(text)):
    v = t.go(v, text[i])
    temp = v

    if not temp.is_term:
        temp = t.get_term(temp)
    
    while temp != t.root:
        for sdvig in temp.sdvigs:
            start_pos = i - temp.len_pat + 1 - sdvig
            if 0 <= start_pos <= len(text) - len(pattern):
                counts[start_pos] += 1
        temp = t.get_term(temp)

zapr_start = [False] * len(text)

for i in range(len(text)):
    if text[i] == zapr_char:
        for j_sdvig in joker_sdvig:
            start_pos = i - j_sdvig
            if 0 <= start_pos <= len(text) - len(pattern):
                zapr_start[start_pos] = True

total_parts = len(parts)
for i in range(len(text) - len(pattern) + 1):
    if counts[i] == total_parts and not zapr_start[i]:
        print(i + 1)

