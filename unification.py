def unify(x, y, substitution):
    if x == y:
        return substitution

    if isinstance(x, str) and x.islower():
        substitution[x] = y
        return substitution

    if isinstance(y, str) and y.islower():
        substitution[y] = x
        return substitution

    if isinstance(x, list) and isinstance(y, list):
        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            substitution = unify(a, b, substitution)

            if substitution is None:
                return None

        return substitution

    return None


def parse(expression):
    name, values = expression.split("(")
    values = values[:-1].split(",")

    return [name.strip()] + [v.strip() for v in values]


e1 = input("Enter first expression: ")
e2 = input("Enter second expression: ")

x = parse(e1)
y = parse(e2)

result = unify(x, y, {})

if result is None:
    print("Unification is not possible")
else:
    print("Unification is successful")
    print("Substitution:", result)
