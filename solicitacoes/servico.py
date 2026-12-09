
from api.erros import nao_encontrado, proibido, recusado
from produtos import repositorio as repo_produtos
from solicitacoes import repositorio as repo
from solicitacoes.solicitacao import SolicitacaoCompra


def _buscar_ou_404(numero):
    pedido = repo.buscar(numero)
    if pedido is None:
        raise nao_encontrado("Solicitação não encontrada.")
    return pedido


def _conferir(erro):
    if erro is not None:
        raise recusado(erro)


def listar(quem):
    return [p.para_dicionario() for p in repo.listar()]


def buscar(numero):
    return _buscar_ou_404(numero).para_dicionario()


def criar(quem, itens):
    if not quem.pode("abrir_pedido"):
        raise proibido()

    if quem.supervisor is None:
        raise recusado("Seu cadastro não tem supervisor.")

    if len(itens) == 0:
        raise recusado("Inclua pelo menos um item.")

    pedido = SolicitacaoCompra(
        repo.proximo_numero(),
        "Lages",
        quem.matricula,
        quem.supervisor
    )

    for item in itens:
        produto = repo_produtos.buscar(item["codigo"])

        if produto is None:
            raise nao_encontrado(
                "Produto " + item["codigo"] + " não encontrado."
            )

        _conferir(
            pedido.adicionar_item(
                produto.codigo,
                produto.nome,
                item["quantidade"]
            )
        )

    repo.salvar(pedido)
    return pedido.para_dicionario()


def aprovar(quem, numero):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.aprovar(quem))
    repo.atualizar(pedido)
    return pedido.para_dicionario()


def reprovar(quem, numero, motivo):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.reprovar(quem, motivo))
    repo.atualizar(pedido)
    return pedido.para_dicionario()


def avancar(quem, numero):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.avancar(quem))
    repo.atualizar(pedido)
    return pedido.para_dicionario()


def cancelar(quem, numero, motivo):
    pedido = _buscar_ou_404(numero)
    _conferir(pedido.cancelar(quem, motivo))
    repo.atualizar(pedido)
    return pedido.para_dicionario()
