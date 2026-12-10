
import re

skolem_count = 0
var_count = 0

def tokenize(s):
    return re.findall(r'<->|->|[~&|!@()]|[A-Za-z0-9_]+', s)

def parse(tokens):
    global pos
    pos = 0

    def expression():
        global pos
        if tokens[pos] == '!':
            pos += 1
            var = tokens[pos]
            pos += 1
            return ('FORALL', var, expression())

        if tokens[pos] == '@':
            pos += 1
            var = tokens[pos]
            pos += 1
            return ('EXISTS', var, expression())

        if tokens[pos] == '~':
            pos += 1
            return ('NOT', expression())

        if tokens[pos] == '(':
            pos += 1
            left = expression()
            op = tokens[pos]
            pos += 1
            right = expression()
            pos += 1
            return (op, left, right)

        name = tokens[pos]
        pos += 1
        args = []

        if pos < len(tokens) and tokens[pos] == '(':
            pos += 1
            while tokens[pos] != ')':
                if tokens[pos] != ',':
                    args.append(tokens[pos])
                pos += 1
            pos += 1

        return ('PRED', name, args)

    return expression()


def eliminate(e):
    op = e[0]

    if op == 'PRED':
        return e

    if op == 'NOT':
        return ('NOT', eliminate(e[1]))

    if op in ('FORALL', 'EXISTS'):
        return (op, e[1], eliminate(e[2]))

    a = eliminate(e[1])
    b = eliminate(e[2])

    if op == '->':
        return ('OR', ('NOT', a), b)

    if op == '<->':
        return ('AND', ('OR', ('NOT', a), b),
                ('OR', ('NOT', b), a))

    return (op, a, b)


def push_not(e):
    op = e[0]

    if op == 'PRED':
        return e

    if op == 'NOT':
        x = e[1]

        if x[0] == 'NOT':
            return push_not(x[1])

        if x[0] == 'AND':
            return ('OR', push_not(('NOT', x[1])),
                    push_not(('NOT', x[2])))

        if x[0] == 'OR':
            return ('AND', push_not(('NOT', x[1])),
                    push_not(('NOT', x[2])))

        if x[0] == 'FORALL':
            return ('EXISTS', x[1], push_not(('NOT', x[2])))

        if x[0] == 'EXISTS':
            return ('FORALL', x[1], push_not(('NOT', x[2])))

        return e

    if op in ('FORALL', 'EXISTS'):
        return (op, e[1], push_not(e[2]))

    return (op, push_not(e[1]), push_not(e[2]))


def standardize(e, env=None):
    global var_count
    if env is None:
        env = {}

    op = e[0]

    if op == 'PRED':
        return ('PRED', e[1], [env.get(x, x) for x in e[2]])

    if op == 'NOT':
        return ('NOT', standardize(e[1], env))

    if op in ('AND', 'OR'):
        return (op, standardize(e[1], env),
                standardize(e[2], env))

    if op in ('FORALL', 'EXISTS'):
        var_count += 1
        new_var = e[1] + str(var_count)
        new_env = env.copy()
        new_env[e[1]] = new_var
        return (op, new_var, standardize(e[2], new_env))


def skolemize(e, universals=None, env=None):
    global skolem_count

    if universals is None:
        universals = []
    if env is None:
        env = {}

    op = e[0]

    if op == 'PRED':
        return ('PRED', e[1], [env.get(x, x) for x in e[2]])

    if op == 'NOT':
        return ('NOT', skolemize(e[1], universals, env))

    if op in ('AND', 'OR'):
        return (op, skolemize(e[1], universals, env),
                skolemize(e[2], universals, env))

    if op == 'FORALL':
        return skolemize(e[2], universals + [e[1]], env)

    if op == 'EXISTS':
        skolem_count += 1
        if universals:
            value = 'f' + str(skolem_count) + '(' + ','.join(universals) + ')'
        else:
            value = 'C' + str(skolem_count)

        new_env = env.copy()
        new_env[e[1]] = value
        return skolemize(e[2], universals, new_env)


def distribute(e):
    op = e[0]

    if op in ('PRED', 'NOT'):
        return e

    if op == 'AND':
        return ('AND', distribute(e[1]), distribute(e[2]))

    a = distribute(e[1])
    b = distribute(e[2])

    if a[0] == 'AND':
        return ('AND', distribute(('OR', a[1], b)),
                distribute(('OR', a[2], b)))

    if b[0] == 'AND':
        return ('AND', distribute(('OR', a, b[1])),
                distribute(('OR', a, b[2])))

    return ('OR', a, b)


def display(e):
    op = e[0]

    if op == 'PRED':
        return e[1] + '(' + ','.join(e[2]) + ')' if e[2] else e[1]

    if op == 'NOT':
        return '~' + display(e[1])

    if op in ('AND', 'OR'):
        symbol = ' & ' if op == 'AND' else ' | '
        left = display(e[1])
        right = display(e[2])

        if e[1][0] == 'OR' and op == 'AND':
            left = '(' + left + ')'
        if e[2][0] == 'OR' and op == 'AND':
            right = '(' + right + ')'

        return left + symbol + right


def convert(formula):
    e = parse(tokenize(formula))
    e = eliminate(e)
    e = push_not(e)
    e = standardize(e)
    e = skolemize(e)
    e = distribute(e)
    return display(e)


formula = input("Enter FOL statement: ")

try:
    print("CNF Output:", convert(formula))
except Exception as error:
    print("Invalid formula:", error)
