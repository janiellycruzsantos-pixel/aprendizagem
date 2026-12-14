from abc import ABC, abstractmethod


class Pagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, valor):
        pass


class PagamentoCartao(Pagamento):
    def processar_pagamento(self, valor):
        return f"Pagamento de R$ {valor:.2f} processado no cartão."


class PagamentoPix(Pagamento):
    def processar_pagamento(self, valor):
        return f"Pagamento de R$ {valor:.2f} realizado via Pix."


cartao = PagamentoCartao()
pix = PagamentoPix()
print(cartao.processar_pagamento(150))
print(pix.processar_pagamento(80))
