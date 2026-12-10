
def is_variable(x):
    return isinstance(x, str) and x.islower() and len(x) == 1


def substitute(x, theta):
    if is_variable(x) and x in theta:
        return substitute(theta[x], theta)

    if isinstance(x, list):
        return [x[0]] + [substitute(a, theta) for a in x[1:]]

    return x


def unify(x, y, theta):
    if theta == "Failure":
        return "Failure"

    if x == y:
        return theta

    if is_variable(x):
        theta[x] = y
        return theta

    if is_variable(y):
        theta[y] = x
        return theta

    if isinstance(x, list) and isinstance(y, list):
        if x[0] != y[0] or len(x) != len(y):
            return "Failure"

        for a, b in zip(x[1:], y[1:]):
            theta = unify(substitute(a, theta),
                          substitute(b, theta), theta)

            if theta == "Failure":
                return "Failure"

        return theta

    return "Failure"


print("Enter first expression:")
e1 = eval(input())

print("Enter second expression:")
e2 = eval(input())

result = unify(e1, e2, {})

if result == "Failure":
    print("Not Unifiable")
else:
    print("Unifiable")
    print("Substitution:", result)
