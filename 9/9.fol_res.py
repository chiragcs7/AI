import re

def tokenize(s):
    return re.findall(r'<->|->|~|\^|v|\(|\)|[A-Za-z0-9_]+', s)

class Expr:
    def __init__(self, op, left=None, right=None):
        self.op = op
        self.left = left
        self.right = right

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consume(self):
        t = self.peek()
        self.pos += 1
        return t

    def parse(self):
        return self.iff()

    def iff(self):
        left = self.imp()
        while self.peek() == '<->':
            self.consume()
            left = Expr('<->', left, self.imp())
        return left

    def imp(self):
        left = self.or_expr()
        if self.peek() == '->':
            self.consume()
            return Expr('->', left, self.imp())
        return left

    def or_expr(self):
        left = self.and_expr()
        while self.peek() == 'v':
            self.consume()
            left = Expr('v', left, self.and_expr())
        return left

    def and_expr(self):
        left = self.not_expr()
        while self.peek() == '^':
            self.consume()
            left = Expr('^', left, self.not_expr())
        return left

    def not_expr(self):
        if self.peek() == '~':
            self.consume()
            return Expr('~', self.not_expr())
        if self.peek() == '(':
            self.consume()
            e = self.iff()
            self.consume()
            return e
        return Expr('VAR', self.consume())


def eliminate(e):
    if e.op == 'VAR':
        return e
    if e.op == '~':
        return Expr('~', eliminate(e.left))
    l, r = eliminate(e.left), eliminate(e.right)

    if e.op == '->':
        return Expr('v', Expr('~', l), r)
    if e.op == '<->':
        return Expr('^', Expr('v', Expr('~', l), r),
                    Expr('v', Expr('~', r), l))
    return Expr(e.op, l, r)


def push_not(e):
    if e.op == 'VAR':
        return e
    if e.op == '~':
        x = e.left
        if x.op == 'VAR':
            return e
        if x.op == '~':
            return push_not(x.left)
        if x.op == '^':
            return push_not(Expr('v', Expr('~', x.left), Expr('~', x.right)))
        if x.op == 'v':
            return push_not(Expr('^', Expr('~', x.left), Expr('~', x.right)))
    return Expr(e.op, push_not(e.left), push_not(e.right))


def distribute(e):
    if e.op in ('VAR', '~'):
        return e

    l, r = distribute(e.left), distribute(e.right)

    if e.op == '^':
        return Expr('^', l, r)

    if l.op == '^':
        return Expr('^', distribute(Expr('v', l.left, r)),
                    distribute(Expr('v', l.right, r)))

    if r.op == '^':
        return Expr('^', distribute(Expr('v', l, r.left)),
                    distribute(Expr('v', l, r.right)))

    return Expr('v', l, r)


def get_clauses(e):
    if e.op == '^':
        return get_clauses(e.left) + get_clauses(e.right)

    def literals(x):
        if x.op == 'VAR':
            return {x.left}
        if x.op == '~':
            return {'~' + x.left.left}
        if x.op == 'v':
            return literals(x.left) | literals(x.right)

    return [frozenset(literals(e))]


def cnf(s):
    e = Parser(tokenize(s)).parse()
    e = eliminate(e)
    e = push_not(e)
    e = distribute(e)
    return get_clauses(e)


def negate(l):
    return l[1:] if l.startswith('~') else '~' + l


def resolve(c1, c2):
    result = []
    for l in c1:
        n = negate(l)
        if n in c2:
            result.append(frozenset((c1 - {l}) | (c2 - {n})))
    return result


def resolution(kb, query):
    clauses = set(kb + cnf("~(" + query + ")"))

    while True:
        new = set()
        arr = list(clauses)

        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                for r in resolve(arr[i], arr[j]):
                    if not r:
                        return True
                    new.add(r)

        if new.issubset(clauses):
            return False

        clauses.update(new)


n = int(input("Enter number of KB statements: "))
kb = []

for i in range(n):
    s = input("Enter statement: ")
    kb.extend(cnf(s))

query = input("Enter query: ")

if resolution(kb, query):
    print("Query is TRUE (Proved)")
else:
    print("Query is FALSE (Not Proved)")