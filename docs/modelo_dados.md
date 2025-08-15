# Modelo de Dados

## Visão Geral

O sistema utiliza um modelo de dados híbrido que combina banco de dados relacional para dados estruturados, cache Redis para dados de mercado em tempo real, e data warehouse para análise histórica e métricas.

## Esquema do Banco de Dados Principal

### 1. Tabela de Usuários (users)

```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) UNIQUE,
    telefone VARCHAR(20),
    data_nascimento DATE,
    perfil_risco ENUM('CONSERVADOR', 'MODERADO', 'SOFISTICADO') NOT NULL,
    horizonte_temporal ENUM('CURTO', 'MEDIO', 'LONGO') NOT NULL,
    capital_inicial DECIMAL(15,2),
    tolerancia_drawdown DECIMAL(5,2),
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ativo BOOLEAN DEFAULT TRUE,
    verificado BOOLEAN DEFAULT FALSE
);
```

### 2. Tabela de Metas de Investimento (investment_goals)

```sql
CREATE TABLE investment_goals (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    valor_objetivo DECIMAL(15,2) NOT NULL,
    valor_atual DECIMAL(15,2) DEFAULT 0,
    prazo_meses INTEGER NOT NULL,
    prioridade ENUM('BAIXA', 'MEDIA', 'ALTA') DEFAULT 'MEDIA',
    categoria ENUM('APOSENTADORIA', 'EDUCACAO', 'VIAGEM', 'IMOVEL', 'OUTROS'),
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ativo BOOLEAN DEFAULT TRUE
);
```

### 3. Tabela de Ativos (assets)

```sql
CREATE TABLE assets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    codigo VARCHAR(20) UNIQUE NOT NULL,
    nome VARCHAR(200) NOT NULL,
    tipo ENUM('ACAO', 'FII', 'ETF', 'BDR', 'CRYPTO') NOT NULL,
    setor VARCHAR(100),
    subsetor VARCHAR(100),
    segmento VARCHAR(100),
    pais VARCHAR(50) DEFAULT 'BRASIL',
    moeda VARCHAR(3) DEFAULT 'BRL',
    market_cap DECIMAL(20,2),
    free_float DECIMAL(5,2),
    data_listagem DATE,
    ativo BOOLEAN DEFAULT TRUE,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 4. Tabela de Dados Fundamentais (fundamental_data)

```sql
CREATE TABLE fundamental_data (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    asset_id UUID REFERENCES assets(id),
    data_referencia DATE NOT NULL,
    receita_liquida DECIMAL(20,2),
    ebitda DECIMAL(20,2),
    lucro_liquido DECIMAL(20,2),
    patrimonio_liquido DECIMAL(20,2),
    divida_total DECIMAL(20,2),
    caixa_equivalente DECIMAL(20,2),
    fluxo_caixa_operacional DECIMAL(20,2),
    capex DECIMAL(20,2),
    dividendos_pagos DECIMAL(20,2),
    acoes_circulacao BIGINT,
    preco_medio_periodo DECIMAL(10,2),
    pe_ratio DECIMAL(10,2),
    pb_ratio DECIMAL(10,2),
    ev_ebitda DECIMAL(10,2),
    roe DECIMAL(5,2),
    roa DECIMAL(5,2),
    margem_ebitda DECIMAL(5,2),
    margem_liquida DECIMAL(5,2),
    payout_ratio DECIMAL(5,2),
    dividend_yield DECIMAL(5,2),
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(asset_id, data_referencia)
);
```

### 5. Tabela de Dados de Mercado (market_data)

```sql
CREATE TABLE market_data (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    asset_id UUID REFERENCES assets(id),
    data_hora TIMESTAMP NOT NULL,
    preco_abertura DECIMAL(10,4),
    preco_maximo DECIMAL(10,4),
    preco_minimo DECIMAL(10,4),
    preco_fechamento DECIMAL(10,4),
    preco_ajustado DECIMAL(10,4),
    volume BIGINT,
    volume_medio_20d BIGINT,
    variacao_percentual DECIMAL(5,2),
    variacao_absoluta DECIMAL(10,4),
    beta DECIMAL(5,2),
    volatilidade_20d DECIMAL(5,2),
    rsi_14 DECIMAL(5,2),
    macd DECIMAL(10,4),
    macd_signal DECIMAL(10,4),
    macd_histogram DECIMAL(10,4),
    bollinger_superior DECIMAL(10,4),
    bollinger_inferior DECIMAL(10,4),
    bollinger_media DECIMAL(10,4),
    data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(asset_id, data_hora)
);
```

### 6. Tabela de Notícias (news)

```sql
CREATE TABLE news (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    titulo VARCHAR(500) NOT NULL,
    conteudo TEXT,
    fonte VARCHAR(100) NOT NULL,
    url VARCHAR(500),
    data_publicacao TIMESTAMP,
    data_coleta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    sentimento_score DECIMAL(3,2),
    impacto_mercado ENUM('POSITIVO', 'NEUTRO', 'NEGATIVO'),
    confianca_sentimento DECIMAL(3,2),
    relevancia_score DECIMAL(3,2),
    categorias TEXT[],
    tags TEXT[],
    ativo BOOLEAN DEFAULT TRUE
);
```

### 7. Tabela de Relacionamento Notícias-Ativos (news_assets)

```sql
CREATE TABLE news_assets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    news_id UUID REFERENCES news(id),
    asset_id UUID REFERENCES assets(id),
    relevancia_score DECIMAL(3,2),
    impacto_estimado ENUM('POSITIVO', 'NEUTRO', 'NEGATIVO'),
    confianca_impacto DECIMAL(3,2),
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 8. Tabela de Recomendações (recommendations)

```sql
CREATE TABLE recommendations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id),
    asset_id UUID REFERENCES assets(id),
    operacao ENUM('COMPRA', 'VENDA', 'NEUTRO', 'COMPRA_FORTE', 'VENDA_FORTE') NOT NULL,
    confianca DECIMAL(3,2) NOT NULL,
    preco_recomendacao DECIMAL(10,4),
    preco_alvo DECIMAL(10,4),
    stop_loss DECIMAL(10,4),
    horizonte_temporal VARCHAR(50),
    justificativa TEXT,
    riscos TEXT[],
    data_recomendacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_expiracao TIMESTAMP,
    status ENUM('ATIVA', 'EXECUTADA', 'CANCELADA', 'EXPIRADA') DEFAULT 'ATIVA',
    ativo BOOLEAN DEFAULT TRUE
);
```

### 9. Tabela de Análise dos Agentes (agent_analysis)

```sql
CREATE TABLE agent_analysis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    recommendation_id UUID REFERENCES recommendations(id),
    agente_tipo ENUM('CONSERVADOR', 'MODERADO', 'SOFISTICADO', 'NOTICIAS', 'FORMATADOR') NOT NULL,
    score DECIMAL(3,2) NOT NULL,
    recomendacao ENUM('COMPRA', 'VENDA', 'NEUTRO', 'COMPRA_FORTE', 'VENDA_FORTE'),
    justificativa TEXT,
    fatores_considerados JSONB,
    confianca_agente DECIMAL(3,2),
    data_analise TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 10. Tabela de Feedback dos Usuários (user_feedback)

```sql
CREATE TABLE user_feedback (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    recommendation_id UUID REFERENCES recommendations(id),
    user_id UUID REFERENCES users(id),
    rating INTEGER CHECK (rating >= 1 AND rating <= 5),
    comentario TEXT,
    utilidade ENUM('MUITO_UTIL', 'UTIL', 'NEUTRO', 'POUCO_UTIL', 'INUTIL'),
    acao_tomada ENUM('COMPROU', 'VENDEU', 'MANTEVE', 'IGNOROU'),
    resultado ENUM('POSITIVO', 'NEGATIVO', 'NEUTRO', 'NAO_APLICADO'),
    data_feedback TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_resultado DATE
);
```

### 11. Tabela de Logs de Eventos (event_logs)

```sql
CREATE TABLE event_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    level ENUM('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL') NOT NULL,
    categoria VARCHAR(100) NOT NULL,
    evento VARCHAR(200) NOT NULL,
    descricao TEXT,
    user_id UUID REFERENCES users(id),
    asset_id UUID REFERENCES assets(id),
    recommendation_id UUID REFERENCES recommendations(id),
    dados_adicionais JSONB,
    ip_address INET,
    user_agent TEXT,
    trace_id VARCHAR(100)
);
```

## Esquema do Cache Redis

### 1. Dados de Mercado em Tempo Real

```
# Chave: market:real_time:{asset_code}
# TTL: 1 minuto
{
  "preco": 32.45,
  "volume": 1500000,
  "variacao": 0.015,
  "timestamp": "2024-01-15T10:30:00Z",
  "indicadores_tecnicos": {
    "rsi": 65.4,
    "macd": 0.25,
    "bollinger_position": 0.7
  }
}
```

### 2. Cache de Recomendações

```
# Chave: recommendations:{user_id}:{asset_code}
# TTL: 1 hora
{
  "recomendacao": "COMPRA",
  "confianca": 0.85,
  "timestamp": "2024-01-15T10:00:00Z",
  "expiracao": "2024-01-15T11:00:00Z"
}
```

### 3. Cache de Análise de Sentimento

```
# Chave: sentiment:{asset_code}
# TTL: 6 horas
{
  "score_geral": 0.6,
  "ultima_atualizacao": "2024-01-15T10:00:00Z",
  "fontes": {
    "noticias": 0.7,
    "redes_sociais": 0.5,
    "relatorios": 0.8
  }
}
```

## Esquema do Data Warehouse

### 1. Fatos de Recomendações (fact_recommendations)

```sql
CREATE TABLE fact_recommendations (
    id BIGSERIAL PRIMARY KEY,
    date_key INTEGER REFERENCES dim_date(date_key),
    user_key INTEGER REFERENCES dim_user(user_key),
    asset_key INTEGER REFERENCES dim_asset(asset_key),
    agent_key INTEGER REFERENCES dim_agent(agent_key),
    operacao VARCHAR(20),
    confianca DECIMAL(3,2),
    preco_recomendacao DECIMAL(10,4),
    preco_alvo DECIMAL(10,4),
    stop_loss DECIMAL(10,4),
    rating_feedback INTEGER,
    resultado_feedback VARCHAR(20),
    lucro_perda DECIMAL(10,4),
    tempo_execucao_horas INTEGER
);
```

### 2. Dimensão de Tempo (dim_date)

```sql
CREATE TABLE dim_date (
    date_key INTEGER PRIMARY KEY,
    data_completa DATE,
    ano INTEGER,
    trimestre INTEGER,
    mes INTEGER,
    dia_semana INTEGER,
    nome_dia_semana VARCHAR(20),
    nome_mes VARCHAR(20),
    feriado BOOLEAN,
    dia_util BOOLEAN
);
```

### 3. Dimensão de Usuário (dim_user)

```sql
CREATE TABLE dim_user (
    user_key INTEGER PRIMARY KEY,
    user_id UUID,
    perfil_risco VARCHAR(20),
    horizonte_temporal VARCHAR(20),
    capital_inicial DECIMAL(15,2),
    regiao VARCHAR(100),
    faixa_etaria VARCHAR(20)
);
```

## Índices e Otimizações

### 1. Índices Primários

```sql
-- Índices para consultas frequentes
CREATE INDEX idx_market_data_asset_date ON market_data(asset_id, data_hora);
CREATE INDEX idx_fundamental_data_asset_date ON fundamental_data(asset_id, data_referencia);
CREATE INDEX idx_recommendations_user_status ON recommendations(user_id, status);
CREATE INDEX idx_event_logs_timestamp_level ON event_logs(timestamp, level);
CREATE INDEX idx_user_feedback_recommendation ON user_feedback(recommendation_id);
```

### 2. Índices Compostos

```sql
-- Índices para consultas complexas
CREATE INDEX idx_market_data_asset_volume ON market_data(asset_id, volume, data_hora);
CREATE INDEX idx_recommendations_asset_confianca ON recommendations(asset_id, confianca, data_recomendacao);
CREATE INDEX idx_news_sentimento_data ON news(sentimento_score, data_publicacao);
```

### 3. Particionamento

```sql
-- Particionamento por data para tabelas grandes
CREATE TABLE market_data_2024 PARTITION OF market_data
FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');

CREATE TABLE event_logs_2024 PARTITION OF event_logs
FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');
```

## Modelo de Dados para APIs

### 1. Request de Recomendação

```json
{
  "user_id": "uuid",
  "asset_codes": ["PETR4", "VALE3", "ITUB4"],
  "perfil_risco": "MODERADO",
  "horizonte_temporal": "MEDIO",
  "incluir_analise_tecnica": true,
  "incluir_analise_fundamentalista": true,
  "incluir_analise_noticias": true,
  "limite_recomendacoes": 5
}
```

### 2. Response de Recomendação

```json
{
  "recomendacoes": [
    {
      "asset": {
        "codigo": "PETR4",
        "nome": "Petrobras PN",
        "setor": "Petróleo e Gás"
      },
      "recomendacao": {
        "operacao": "COMPRA",
        "confianca": 0.85,
        "preco_atual": 32.45,
        "preco_alvo": 38.50,
        "stop_loss": 29.80,
        "horizonte_temporal": "6-12 meses"
      },
      "analise_agentes": {
        "conservador": {"score": 0.7, "recomendacao": "NEUTRO"},
        "moderado": {"score": 0.8, "recomendacao": "COMPRA"},
        "sofisticado": {"score": 0.9, "recomendacao": "COMPRA_FORTE"}
      },
      "fatores_mercado": {
        "sentimento_noticias": 0.6,
        "tendencia_setorial": "ALTA",
        "volatilidade_mercado": "MEDIA"
      },
      "justificativa": "Análise técnica e fundamentalista favorável...",
      "riscos": ["Volatilidade do setor", "Dependência do preço do petróleo"]
    }
  ],
  "metadata": {
    "timestamp": "2024-01-15T10:30:00Z",
    "versao_modelo": "1.2.0",
    "confianca_geral": 0.82
  }
}
```

## Considerações de Performance

### 1. Estratégias de Cache

- **Cache em Memória**: Dados frequentemente acessados
- **Cache Distribuído**: Redis para dados compartilhados
- **Cache de Consultas**: Resultados de análises complexas

### 2. Otimizações de Consulta

- **Materialized Views**: Para relatórios complexos
- **Query Optimization**: Análise e otimização de consultas
- **Connection Pooling**: Gerenciamento eficiente de conexões

### 3. Backup e Recuperação

- **Backup Incremental**: Diário com backup completo semanal
- **Point-in-Time Recovery**: Recuperação para momento específico
- **Replicação**: Sincronização em tempo real entre instâncias 