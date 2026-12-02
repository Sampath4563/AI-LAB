def resolve(c1, c2):
    result = []

    for l1 in c1:
        for l2 in c2:
            if l1 == "!" + l2 or l2 == "!" + l1:
                new_clause = (set(c1) | set(c2)) - {l1, l2}
                result.append(new_clause)

    return result


kb = []

n = int(input("Enter number of clauses: "))

print("Enter clauses (use ! for negation, | for OR)")
for i in range(n):
    clause = input("Clause: ").replace(" ", "").split("|")
    kb.append(set(clause))

query = input("Enter query to prove: ").strip()

kb.append({"!" + query})

print("\nKnowledge Base:", kb)
print("Negated Query added:", "!" + query)

while True:
    new_clauses = []

    for i in range(len(kb)):
        for j in range(i + 1, len(kb)):
            resolvents = resolve(kb[i], kb[j])

            for r in resolvents:
                if len(r) == 0:
                    print("\nEmpty clause obtained!")
                    print("Query is PROVED using Resolution.")
                    exit()

                if r not in kb and r not in new_clauses:
                    new_clauses.append(r)

    if not new_clauses:
        print("\nQuery cannot be proved.")
        break

    kb.extend(new_clauses)
    print("New clauses generated:", new_clauses)
