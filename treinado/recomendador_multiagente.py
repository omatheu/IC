import yfinance as yf
import pandas as pd

from agentes.conservador import AgenteConservador
from agentes.ml_supervisionado import AgenteMLSupervisionado

# Função auxiliar para coleta dos dados (igual ao usado no treino)
def coletar_dados(tickers):
    dfs = []
    for ticker in tickers:
        df = yf.download(ticker, period='30d')
        df['ticker'] = ticker
        df['retorno'] = df['Close'].pct_change().fillna(0)
        media = df[['retorno']].mean().to_frame().T
        media['ticker'] = ticker
        dfs.append(media)
    return pd.concat(dfs, ignore_index=True)

# Lista de ativos para testar
tickers = ['PETR4.SA', 'VALE3.SA', 'ITUB4.SA']

# Coleta os dados
dados = coletar_dados(tickers)
dados_features = dados[['retorno']]  # usado pelo agente ML

# Instancia os agentes
agente_regra = AgenteConservador()
agente_ml = AgenteMLSupervisionado()

# Cada agente faz sua recomendação
regras = agente_regra.recomendar(dados)
ml = agente_ml.recomendar(dados_features)

# Combina as decisões (aqui usamos maioria simples)
decisao_final = []
for i in range(len(tickers)):
    votos = [regras[i], ml[i]]
    decisao = 1 if sum(votos) >= 1 else 0
    decisao_final.append(decisao)

# Exibe resultado
for i, ticker in enumerate(tickers):
    status = "RECOMENDADO ✅" if decisao_final[i] else "NÃO RECOMENDADO ❌"
    print(f"{ticker}: {status} (Regra={regras[i]} | ML={ml[i]})")
