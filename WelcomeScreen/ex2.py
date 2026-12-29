Ali = ["Python", "C", "Java", "JavaScript", "Rust"]
Bilal   = ["Python", "JavaScript", "Go", "C", "Swift"]

ali = set(Ali)
bilal = set(Bilal)

communes = []

for i in Ali:
    for j in Bilal:
        if i == j:
            communes.append(i)


notCommun = []

for i in Ali:
    for j in Bilal:
        if i not in j and i not in communes:

            notCommun.append(i)

        if j not in i and j not in communes:
            notCommun.append(j)



print(set(notCommun))

Diff = ali.symmetric_difference(bilal)

print(Diff)