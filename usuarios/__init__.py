
# Status da solicitação
AGUARDANDO = "aguardando_aprovacao"
REPROVADO = "sem_aprovacao_gestor"
SOLICITADO = "solicitado"
RECEBIDO = "recebido"
ENTREGUE = "entregue"
CANCELADO = "cancelado"

# Etapas do andamento
ANDAMENTO = [SOLICITADO, RECEBIDO, ENTREGUE]
ENCERRADOS = [ENTREGUE, CANCELADO]


class SolicitacaoCompra:

    # Cria uma nova solicitação
    def __init__(self, numero, unidade, solicitante, supervisor):
        self.numero = numero
        self.unidade = unidade
        self.solicitante = solicitante
        self.supervisor = supervisor
        self.itens = []
        self.status = AGUARDANDO
        self.historico = []
        self._registrar(solicitante, "Solicitação aberta")

    # Registra as mudanças no histórico
    def _registrar(self, quem, nota):
        self.historico.append({
            "status": self.status,
            "quem": quem,
            "nota": nota
        })

    # Adiciona itens à solicitação
    def adicionar_item(self, codigo, nome, quantidade):
        if self.status != AGUARDANDO:
            return "Depois de aprovada, a solicitação não recebe itens novos."

        if quantidade <= 0:
            return "A quantidade precisa ser maior que zero."

        self.itens.append({
            "codigo": codigo,
            "nome": nome,
            "quantidade": quantidade
        })
        return None

    # Aprova a solicitação
    def aprovar(self, usuario):
        if not usuario.pode("aprovar_pedido") or usuario.matricula != self.supervisor:
            return "Só o supervisor desta solicitação pode aprová-la."

        if self.status != AGUARDANDO:
            return "Só dá para aprovar o que está aguardando aprovação."

        if len(self.itens) == 0:
            return "A solicitação não tem itens."

        self.status = SOLICITADO
        self._registrar(usuario.matricula, "Aprovada")
        return None
