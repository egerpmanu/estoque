
GUARDANDO = "aguardando_aprovacao"
REPROVADO = "sem_aprovacao_gestor"
SOLICITADO = "solicitado"
RECEBIDO = "recebido"
ENTREGUE = "entregue"
CANCELADO = "cancelado"

ANDAMENTO = [SOLICITADO, RECEBIDO, ENTREGUE]
ENCERRADOS = [ENTREGUE, CANCELADO]


class SolicitacaoCompra:
    def __init__(self, numero, unidade, solicitante, supervisor):
        self.numero = numero
        self.unidade = unidade
        self.solicitante = solicitante
        self.supervisor = supervisor
        self.itens = []
        self.status = GUARDANDO
        self.historico = []
        self._registrar(solicitante, "Solicitação aberta")

    @classmethod
    def do_banco(cls, linha, itens, historico):
        pedido = cls(
            linha["numero"],
            linha["unidade"],
            linha["solicitante"],
            linha["supervisor"]
        )
        pedido.status = linha["status"]
        pedido.itens = itens
        pedido.historico = historico
        return pedido

    def _registrar(self, quem, nota):
        self.historico.append({
            "status": self.status,
            "quem": quem,
            "nota": nota
        })

    def adicionar_item(self, codigo, nome, quantidade):
        if self.status != GUARDANDO:
            return "Só é possível adicionar itens enquanto aguarda aprovação."
        if quantidade <= 0:
            return "A quantidade precisa ser maior que zero."
        self.itens.append({
            "codigo": codigo,
            "nome": nome,
            "quantidade": quantidade
        })

    def aprovar(self, usuario):
        if not usuario.pode("aprovar_pedido") or usuario.matricula != self.supervisor:
            return "Só o supervisor desta solicitação pode aprová-la."
        if self.status != GUARDANDO:
            return "Só dá para aprovar o que está aguardando aprovação."
        if not self.itens:
            return "Adicione pelo menos um item."
        self.status = SOLICITADO
        self._registrar(usuario.matricula, "Aprovada")

    def reprovar(self, usuario, motivo):
        if not usuario.pode("aprovar_pedido") or usuario.matricula != self.supervisor:
            return "Só o supervisor desta solicitação pode reprová-la."
        if self.status != GUARDANDO:
            return "Só dá para reprovar o que está aguardando aprovação."
        if motivo.strip() == "":
            return "Informe o motivo da reprovação."
        self.status = REPROVADO
        self._registrar(usuario.matricula, motivo)

    def avancar(self, usuario):
        if not usuario.pode("andamento_pedido"):
            return "Só o almoxarifado mexe no andamento da compra."
        if self.status not in ANDAMENTO or self.status == ENTREGUE:
            return "Esta solicitação não está em andamento."
        posicao = ANDAMENTO.index(self.status)
        self.status = ANDAMENTO[posicao + 1]
        self._registrar(usuario.matricula, "Etapa concluída")

    def cancelar(self, usuario, motivo):
        if self.status in ENCERRADOS:
            return "Esta solicitação já está encerrada."
        if usuario.pode("cancelar_pedido"):
            self.status = CANCELADO
            self._registrar(usuario.matricula, motivo)
            return
        if usuario.matricula != self.solicitante:
            return "Só quem abriu ou o almoxarifado pode cancelar."
        if self.status not in [GUARDANDO, REPROVADO]:
            return "Depois de aprovada, só o almoxarifado pode cancelar."
        self.status = CANCELADO
        self._registrar(usuario.matricula, motivo)

    def para_dicionario(self):
        return {
            "numero": self.numero,
            "unidade": self.unidade,
            "solicitante": self.solicitante,
            "supervisor": self.supervisor,
            "status": self.status,
            "itens": self.itens,
            "historico": self.historico
        }

