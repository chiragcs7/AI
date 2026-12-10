
def forward_chaining(rules, facts, query):
    kb = set(facts)

    while True:
        new_fact = False

        for premises, conclusion in rules:
            for fact in list(kb):
                name, value = fact.split("(")
                value = value[:-1]

                conditions = [p.replace("x", value) for p in premises]
                result = conclusion.replace("x", value)

                if all(c in kb for c in conditions):
                    if result not in kb:
                        kb.add(result)
                        print("Added:", result)
                        new_fact = True

        if query in kb:
            return True

        if not new_fact:
            return False


def backward_chaining(rules, facts, goal):
    if goal in facts:
        return True

    for premises, conclusion in rules:
        if conclusion.split("(")[0] == goal.split("(")[0]:
            value = goal.split("(")[1][:-1]
            conditions = [p.replace("x", value) for p in premises]

            if all(backward_chaining(rules, facts, p)
                   for p in conditions):
                return True

    return False


# Input rules
n = int(input("Enter number of rules: "))
rules = []

for i in range(n):
    rule = input("Enter rule: ")
    left, right = rule.split("=>")
    premises = [p.strip() for p in left.split("&")]
    rules.append((premises, right.strip()))

# Input facts
m = int(input("Enter number of facts: "))
facts = []

for i in range(m):
    facts.append(input("Enter fact: ").strip())

query = input("Enter query: ")

fc = forward_chaining(rules, facts, query)
bc = backward_chaining(rules, set(facts), query)

print("\nForward Chaining:", "PROVED" if fc else "NOT PROVED")
print("Backward Chaining:", "PROVED" if bc else "NOT PROVED")
