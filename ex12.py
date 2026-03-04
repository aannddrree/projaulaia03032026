alunos = [
    ("Ana", 8),
    ("Pedro", 6),
    ("Maria", 9)
]
print(alunos)
alunos.sort(key=lambda x: x[1])
print(alunos)