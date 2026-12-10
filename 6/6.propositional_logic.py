
import itertools
import re

def check_entailment(kb, query):
    text = " ".join(kb) + " " + query

    symbols = set(re.findall(r'\b[A-Z]\b', text))
    symbols = sorted(symbols)

    for values in itertools.product([True, False], repeat=len(symbols)):
        env = dict(zip(symbols, values))

        if all(eval(rule, {}, env) for rule in kb):
            if not eval(query, {}, env):
                return "Not Entailed"

    return "Entailed"


def main():
    n = int(input("Enter number of KB statements: "))

    kb = []

    for i in range(n):
        rule = input("Enter rule: ")
        kb.append(rule)

    query = input("Enter query: ")

    result = check_entailment(kb, query)

    print("\nResult:", result)


main()
