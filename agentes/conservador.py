from .base import AgenteBase

class AgenteConservador(AgenteBase):
    def recomendar(self, dados):
        """
        Regras simples: recomenda se o retorno for maior que 0.02 (2%)
        Espera um DataFrame com coluna 'retorno'.
        """
        return [1 if float(row['retorno']) > 0.02 else 0 for _, row in dados.iterrows()]
