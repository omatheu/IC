import pickle
import os
import pandas as pd
from .base import AgenteBase

class AgenteMLSupervisionado(AgenteBase):
    def __init__(self, caminho_modelo='./modelos/agente_ml.pkl'):
        if not os.path.exists(caminho_modelo):
            raise FileNotFoundError(f"Modelo não encontrado em {caminho_modelo}")
        with open(caminho_modelo, 'rb') as f:
            self.modelo = pickle.load(f)

    def recomendar(self, dados):
        """
        Espera um DataFrame com as mesmas features usadas no treino.
        """
        return self.modelo.predict(dados).tolist()
