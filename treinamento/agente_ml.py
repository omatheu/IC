import yfinance as yf
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# Lista de ativos e rótulos simulados
tickers = ['PETR4.SA', 'VALE3.SA', 'ITUB4.SA']
labels = [1, 0, 1]  # 1 = recomendar, 0 = não recomendar

# Coleta dos dados (últimos 30 dias)
def coletar_dados(tickers):
    dfs = []
    for ticker in tickers:
        df = yf.download(ticker, period='30d')
        df['ticker'] = ticker
        df['retorno'] = df['Close'].pct_change().fillna(0)
        df = df[['retorno']].mean().to_frame().T  # média de retorno
        dfs.append(df)
    return pd.concat(dfs, ignore_index=True)

# Coleta e rótulo
X = coletar_dados(tickers)
y = labels

# Treinamento
modelo = RandomForestClassifier(n_estimators=10)
modelo.fit(X, y)

# Salvando modelo
with open('./modelos/agente_ml.pkl', 'wb') as f:
    pickle.dump(modelo, f)

print("Modelo treinado e salvo com sucesso.")
