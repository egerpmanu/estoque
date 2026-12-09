from solicitacoes import repositorio as repo

print("Próximo número:", repo.proximo_numero())

pedido = repo.buscar("2026-0001")
print("Solicitação:", pedido)

lista = repo.listar()
print("Total:", len(lista))

for p in lista:
    print(p.numero, p.status)
