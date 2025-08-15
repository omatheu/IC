# API e Interfaces

## Visão Geral

O sistema oferece múltiplas interfaces para interação, incluindo APIs REST para integração com sistemas externos, WebSocket para comunicação em tempo real, e uma interface web para usuários finais.

## Arquitetura das APIs

### 1. Camadas da API

```
Cliente → API Gateway → Load Balancer → Serviços → Banco de Dados
   ↓           ↓            ↓           ↓           ↓
Interface   Roteamento   Distribuição  Lógica      Persistência
```

### 2. Componentes Principais

- **API Gateway**: Roteamento, autenticação e rate limiting
- **Load Balancer**: Distribuição de carga entre instâncias
- **Serviços**: Microserviços especializados
- **Cache**: Redis para dados frequentemente acessados
- **Message Queue**: RabbitMQ/Kafka para comunicação assíncrona

## API REST Principal

### 1. Autenticação e Autorização

#### POST /auth/login
```json
{
  "email": "usuario@exemplo.com",
  "password": "senha123"
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 3600,
  "user": {
    "id": "user-123",
    "email": "usuario@exemplo.com",
    "nome": "João Silva",
    "perfil_risco": "MODERADO",
    "horizonte_temporal": "MEDIO"
  }
}
```

#### POST /auth/refresh
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

#### POST /auth/logout
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### 2. Gerenciamento de Usuários

#### GET /users/profile
**Headers:** `Authorization: Bearer {token}`

**Response:**
```json
{
  "id": "user-123",
  "email": "usuario@exemplo.com",
  "nome": "João Silva",
  "cpf": "123.456.789-00",
  "telefone": "+55 11 99999-9999",
  "data_nascimento": "1985-03-15",
  "perfil_risco": "MODERADO",
  "horizonte_temporal": "MEDIO",
  "capital_inicial": 50000.00,
  "tolerancia_drawdown": 0.15,
  "data_criacao": "2024-01-01T00:00:00Z",
  "data_atualizacao": "2024-01-15T10:30:00Z"
}
```

#### POST /users/register
**Endpoint para cadastro de novos usuários**

**Request:**
```json
{
  "email": "joao.silva@exemplo.com",
  "password": "Senha123!",
  "confirm_password": "Senha123!",
  "nome": "João Silva Santos",
  "cpf": "123.456.789-00",
  "telefone": "+55 11 99999-9999",
  "data_nascimento": "1985-03-15",
  "endereco": {
    "cep": "01234-567",
    "logradouro": "Rua das Flores, 123",
    "complemento": "Apto 45",
    "bairro": "Centro",
    "cidade": "São Paulo",
    "estado": "SP"
  },
  "perfil_investimento": {
    "perfil_risco": "MODERADO",
    "horizonte_temporal": "MEDIO",
    "capital_inicial": 50000.00,
    "capital_mensal": 2000.00,
    "tolerancia_drawdown": 0.15,
    "objetivo_principal": "CRESCIMENTO",
    "experiencia_mercado": "INTERMEDIARIO",
    "conhecimento_investimentos": "MEDIO"
  },
  "metas_financeiras": [
    {
      "nome": "Aposentadoria",
      "descricao": "Plano de aposentadoria com renda mensal de R$ 10.000",
      "valor_objetivo": 2000000.00,
      "prazo_meses": 240,
      "prioridade": "ALTA",
      "categoria": "APOSENTADORIA"
    },
    {
      "nome": "Entrada de Imóvel",
      "descricao": "Entrada para apartamento de R$ 500.000",
      "valor_objetivo": 100000.00,
      "prazo_meses": 60,
      "prioridade": "MEDIA",
      "categoria": "IMOVEL"
    }
  ],
  "preferencias_investimento": {
    "setores_favoritos": ["Tecnologia", "Saúde", "Energia Renovável"],
    "setores_evitar": ["Tabaco", "Armas", "Bebidas Alcoólicas"],
    "tamanho_empresa": ["LARGE_CAP", "MID_CAP"],
    "tipo_ativo": ["ACAO", "FII", "ETF"],
    "exposicao_internacional": true,
    "exposicao_criptomoedas": false
  },
  "situacao_financeira": {
    "renda_mensal": 8000.00,
    "despesas_mensais": 4000.00,
    "reserva_emergencia": 20000.00,
    "outros_investimentos": 15000.00,
    "dividas": 5000.00,
    "imoveis": 300000.00,
    "veiculos": 50000.00
  },
  "termos_aceitos": {
    "politica_privacidade": true,
    "termos_uso": true,
    "politica_investimento": true,
    "comunicacoes_marketing": false
  }
}
```

**Response (201 Created):**
```json
{
  "user": {
    "id": "user-123",
    "email": "joao.silva@exemplo.com",
    "nome": "João Silva Santos",
    "cpf": "123.456.789-00",
    "perfil_risco": "MODERADO",
    "horizonte_temporal": "MEDIO",
    "capital_inicial": 50000.00,
    "status": "PENDENTE_VERIFICACAO",
    "data_criacao": "2024-01-15T10:30:00Z"
  },
  "metas": [
    {
      "id": "goal-123",
      "nome": "Aposentadoria",
      "valor_objetivo": 2000000.00,
      "prazo_meses": 240,
      "progresso": 0.0
    },
    {
      "id": "goal-124",
      "nome": "Entrada de Imóvel",
      "valor_objetivo": 100000.00,
      "prazo_meses": 60,
      "progresso": 0.0
    }
  ],
  "perfil_analisado": {
    "score_perfil": 0.78,
    "recomendacoes": [
      "Considerar aumentar reserva de emergência para 6 meses de despesas",
      "Diversificar investimentos incluindo renda fixa",
      "Avaliar exposição a setores cíclicos"
    ],
    "riscos_identificados": [
      "Concentração em setores específicos",
      "Horizonte temporal pode ser muito otimista",
      "Necessidade de proteção contra inflação"
    ]
  },
  "message": "Usuário cadastrado com sucesso. Verifique seu email para ativação da conta."
}
```

#### PUT /users/profile
**Headers:** `Authorization: Bearer {token}`

**Request:**
```json
{
  "nome": "João Silva Santos",
  "telefone": "+55 11 88888-8888",
  "perfil_risco": "SOFISTICADO",
  "horizonte_temporal": "LONGO",
  "capital_inicial": 75000.00,
  "tolerancia_drawdown": 0.25
}
```

#### GET /users/investment-goals
**Headers:** `Authorization: Bearer {token}`

**Response:**
```json
{
  "goals": [
    {
      "id": "goal-123",
      "nome": "Aposentadoria",
      "descricao": "Plano de aposentadoria com renda mensal",
      "valor_objetivo": 2000000.00,
      "valor_atual": 150000.00,
      "prazo_meses": 240,
      "prioridade": "ALTA",
      "categoria": "APOSENTADORIA",
      "progresso": 0.075
    }
  ]
}
```

#### POST /users/investment-goals
**Headers:** `Authorization: Bearer {token}`

**Request:**
```json
{
  "nome": "Viagem Internacional",
  "descricao": "Viagem para Europa com família",
  "valor_objetivo": 25000.00,
  "prazo_meses": 18,
  "prioridade": "MEDIA",
  "categoria": "VIAGEM"
}
```

#### PUT /users/investment-goals/{goal_id}
**Headers:** `Authorization: Bearer {token}`

**Request:**
```json
{
  "nome": "Viagem Internacional Atualizada",
  "descricao": "Viagem para Europa com família - Destino: Itália e França",
  "valor_objetivo": 30000.00,
  "prazo_meses": 24,
  "prioridade": "ALTA"
}
```

#### GET /users/investment-profile/analysis
**Headers:** `Authorization: Bearer {token}`

**Response:**
```json
{
  "perfil_atual": {
    "perfil_risco": "MODERADO",
    "horizonte_temporal": "MEDIO",
    "capital_inicial": 50000.00,
    "capital_mensal": 2000.00,
    "tolerancia_drawdown": 0.15,
    "objetivo_principal": "CRESCIMENTO",
    "experiencia_mercado": "INTERMEDIARIO",
    "conhecimento_investimentos": "MEDIO"
  },
  "analise_detalhada": {
    "score_perfil": 0.78,
    "classificacao": "INVESTIDOR_CRESCIMENTO",
    "perfil_recomendado": "MODERADO",
    "ajustes_sugeridos": [
      {
        "campo": "tolerancia_drawdown",
        "valor_atual": 0.15,
        "valor_sugerido": 0.20,
        "justificativa": "Para melhor aproveitamento de oportunidades de mercado"
      }
    ]
  },
  "metas_analisadas": [
    {
      "id": "goal-123",
      "nome": "Aposentadoria",
      "viabilidade": {
        "score": 0.85,
        "status": "VIÁVEL",
        "analise": "Meta realista considerando capital mensal e horizonte temporal"
      },
      "estrategia_sugerida": {
        "alocacao": {
          "acoes": 0.60,
          "renda_fixa": 0.30,
          "fii": 0.10
        },
        "setores_recomendados": ["Tecnologia", "Saúde", "Energia Renovável"],
        "riscos_identificados": ["Concentração em setores cíclicos"]
      }
    }
  ],
  "recomendacoes_gerais": [
    {
      "categoria": "ALOCACAO",
      "descricao": "Considerar 60% em ações, 30% em renda fixa, 10% em FIIs",
      "prioridade": "ALTA",
      "impacto": "BALANCEAMENTO_RISCO_RETORNO"
    },
    {
      "categoria": "DIVERSIFICACAO",
      "descricao": "Aumentar exposição internacional para 20% do portfolio",
      "prioridade": "MEDIA",
      "impacto": "REDUCAO_RISCO_SISTEMICO"
    },
    {
      "categoria": "PROTECAO",
      "descricao": "Manter reserva de emergência de 6 meses de despesas",
      "prioridade": "ALTA",
      "impacto": "SEGURANCA_FINANCEIRA"
    }
  ],
  "riscos_identificados": [
    {
      "tipo": "CONCENTRACAO_SETORIAL",
      "descricao": "Alta exposição a setores de tecnologia e saúde",
      "severidade": "MEDIA",
      "mitigacao": "Diversificar para setores defensivos como utilities e consumer staples"
    },
    {
      "tipo": "HORIZONTE_TEMPORAL",
      "descricao": "Horizonte pode ser otimista para metas estabelecidas",
      "severidade": "BAIXA",
      "mitigacao": "Considerar estender prazo ou aumentar aportes mensais"
    }
  ],
  "projecoes": {
    "portfolio_12_meses": {
      "valor_estimado": 75000.00,
      "retorno_esperado": 0.15,
      "volatilidade_esperada": 0.18
    },
    "portfolio_60_meses": {
      "valor_estimado": 180000.00,
      "retorno_esperado": 0.12,
      "volatilidade_esperada": 0.15
    }
  }
}
```

#### PUT /users/investment-profile
**Headers:** `Authorization: Bearer {token}`

**Request:**
```json
{
  "perfil_risco": "SOFISTICADO",
  "horizonte_temporal": "LONGO",
  "capital_mensal": 3000.00,
  "tolerancia_drawdown": 0.25,
  "objetivo_principal": "CRESCIMENTO_AGRESSIVO",
  "experiencia_mercado": "AVANCADO",
  "conhecimento_investimentos": "ALTO",
  "preferencias_investimento": {
    "setores_favoritos": ["Tecnologia", "Saúde", "Energia Renovável", "Fintech"],
    "setores_evitar": ["Tabaco", "Armas"],
    "tamanho_empresa": ["SMALL_CAP", "MID_CAP", "LARGE_CAP"],
    "tipo_ativo": ["ACAO", "FII", "ETF", "CRYPTO"],
    "exposicao_internacional": true,
    "exposicao_criptomoedas": true
  }
}
```

**Response:**
```json
{
  "perfil_atualizado": {
    "perfil_risco": "SOFISTICADO",
    "horizonte_temporal": "LONGO",
    "capital_mensal": 3000.00,
    "tolerancia_drawdown": 0.25,
    "objetivo_principal": "CRESCIMENTO_AGRESSIVO"
  },
  "analise_perfil": {
    "score_perfil": 0.85,
    "mudancas_significativas": [
      "Perfil de risco alterado de MODERADO para SOFISTICADO",
      "Horizonte temporal alterado de MEDIO para LONGO",
      "Capital mensal aumentado de R$ 2.000 para R$ 3.000"
    ],
    "impacto_recomendacoes": [
      "Recomendações serão mais agressivas e focadas em crescimento",
      "Maior exposição a small caps e setores emergentes",
      "Considerar estratégias de alavancagem e derivativos"
    ],
    "riscos_adicionais": [
      "Maior volatilidade esperada no portfolio",
      "Necessidade de monitoramento mais frequente",
      "Possível necessidade de ajustes de stop loss mais apertados"
    ]
  },
  "recomendacoes_ajustadas": [
    {
      "tipo": "ALOCACAO",
      "descricao": "Considerar aumentar exposição a small caps para 30% do portfolio",
      "prioridade": "ALTA"
    },
    {
      "tipo": "PROTECAO",
      "descricao": "Implementar estratégias de hedge para proteger contra drawdowns",
      "prioridade": "MEDIA"
    },
    {
      "tipo": "DIVERSIFICACAO",
      "descricao": "Avaliar exposição internacional para 40% do portfolio",
      "prioridade": "MEDIA"
    }
  ]
}
```

### 3. Recomendações de Investimento

#### POST /recommendations/generate
**Headers:** `Authorization: Bearer {token}`

**Request:**
```json
{
  "asset_codes": ["PETR4", "VALE3", "ITUB4"],
  "perfil_risco": "MODERADO",
  "horizonte_temporal": "MEDIO",
  "incluir_analise_tecnica": true,
  "incluir_analise_fundamentalista": true,
  "incluir_analise_noticias": true,
  "limite_recomendacoes": 5,
  "preferencias": {
    "setores_favoritos": ["Tecnologia", "Saúde"],
    "setores_evitar": ["Tabaco", "Armas"],
    "tamanho_empresa": ["LARGE_CAP", "MID_CAP"]
  }
}
```

**Response:**
```json
{
  "recomendacoes": [
    {
      "id": "rec-123",
      "asset": {
        "codigo": "PETR4",
        "nome": "Petrobras PN",
        "setor": "Petróleo e Gás",
        "subsetor": "Exploração e Produção",
        "pais": "BRASIL",
        "moeda": "BRL"
      },
      "recomendacao": {
        "operacao": "COMPRA",
        "confianca": 0.85,
        "preco_atual": 32.45,
        "preco_alvo": 38.50,
        "stop_loss": 29.80,
        "horizonte_temporal": "6-12 meses",
        "potencial_retorno": 0.186
      },
      "analise_agentes": {
        "conservador": {
          "score": 0.7,
          "recomendacao": "NEUTRO",
          "justificativa": "Dividendos atrativos, mas volatilidade alta"
        },
        "moderado": {
          "score": 0.8,
          "recomendacao": "COMPRA",
          "justificativa": "Valor fundamental atrativo com crescimento sustentável"
        },
        "sofisticado": {
          "score": 0.9,
          "recomendacao": "COMPRA_FORTE",
          "justificativa": "Oportunidade de crescimento agressivo com inovação tecnológica"
        }
      },
      "fatores_mercado": {
        "sentimento_noticias": 0.6,
        "tendencia_setorial": "ALTA",
        "volatilidade_mercado": "MEDIA",
        "correlacao_ibovespa": 0.75
      },
      "justificativa": "Análise técnica e fundamentalista favorável com suporte de notícias positivas sobre o setor de energia renovável.",
      "riscos": [
        "Volatilidade do preço do petróleo",
        "Dependência de políticas governamentais",
        "Riscos ambientais e regulatórios"
      ],
      "indicadores_tecnicos": {
        "rsi": 65.4,
        "macd": 0.25,
        "bollinger_position": 0.7,
        "suporte_resistencia": {
          "suporte": 30.50,
          "resistencias": [35.20, 38.80]
        }
      },
      "indicadores_fundamentalistas": {
        "pe_ratio": 8.5,
        "pb_ratio": 1.2,
        "roe": 18.5,
        "dividend_yield": 4.2,
        "debt_to_equity": 0.45
      },
      "data_recomendacao": "2024-01-15T10:30:00Z",
      "data_expiracao": "2024-01-22T10:30:00Z"
    }
  ],
  "metadata": {
    "timestamp": "2024-01-15T10:30:00Z",
    "versao_modelo": "1.2.0",
    "confianca_geral": 0.82,
    "tempo_processamento_ms": 1250,
    "agentes_utilizados": ["CONSERVADOR", "MODERADO", "SOFISTICADO", "NOTICIAS"]
  }
}
```

#### GET /recommendations/{id}
**Headers:** `Authorization: Bearer {token}`

**Response:**
```json
{
  "id": "rec-123",
  "status": "ATIVA",
  "asset": {
    "codigo": "PETR4",
    "nome": "Petrobras PN"
  },
  "recomendacao": {
    "operacao": "COMPRA",
    "confianca": 0.85,
    "preco_alvo": 38.50,
    "stop_loss": 29.80
  },
  "performance": {
    "preco_atual": 33.20,
    "variacao_desde_recomendacao": 0.023,
    "tempo_decorrido_dias": 3,
    "status_alvo": "EM_ANDAMENTO",
    "status_stop_loss": "SEGURANCA"
  },
  "historico_precos": [
    {
      "data": "2024-01-15",
      "preco": 32.45
    },
    {
      "data": "2024-01-16",
      "preco": 32.80
    },
    {
      "data": "2024-01-17",
      "preco": 33.20
    }
  ]
}
```

#### GET /recommendations/history
**Headers:** `Authorization: Bearer {token}`

**Query Parameters:**
- `page`: Número da página (default: 1)
- `limit`: Itens por página (default: 20)
- `status`: Filtro por status (ATIVA, EXECUTADA, CANCELADA, EXPIRADA)
- `operacao`: Filtro por operação (COMPRA, VENDA, NEUTRO)
- `data_inicio`: Data de início (YYYY-MM-DD)
- `data_fim`: Data de fim (YYYY-MM-DD)

**Response:**
```json
{
  "recomendacoes": [
    {
      "id": "rec-123",
      "asset": "PETR4",
      "operacao": "COMPRA",
      "confianca": 0.85,
      "data_recomendacao": "2024-01-15T10:30:00Z",
      "status": "ATIVA",
      "performance": {
        "variacao_percentual": 0.023,
        "tempo_dias": 3
      }
    }
  ],
  "paginacao": {
    "pagina_atual": 1,
    "total_paginas": 5,
    "total_itens": 95,
    "itens_por_pagina": 20
  }
}
```

### 4. Dados de Mercado

#### GET /market/assets/{code}/quote
**Headers:** `Authorization: Bearer {token}`

**Response:**
```json
{
  "asset": {
    "codigo": "PETR4",
    "nome": "Petrobras PN",
    "setor": "Petróleo e Gás"
  },
  "quote": {
    "preco_atual": 33.20,
    "variacao_percentual": 0.023,
    "variacao_absoluta": 0.75,
    "preco_abertura": 32.45,
    "preco_maximo": 33.50,
    "preco_minimo": 32.30,
    "volume": 1500000,
    "volume_medio_20d": 1200000,
    "timestamp": "2024-01-15T10:30:00Z"
  },
  "indicadores_tecnicos": {
    "rsi": 65.4,
    "macd": 0.25,
    "bollinger": {
      "superior": 35.20,
      "inferior": 29.80,
      "media": 32.50
    }
  }
}
```

#### GET /market/assets/{code}/fundamentals
**Headers:** `Authorization: Bearer {token}`

**Response:**
```json
{
  "asset": {
    "codigo": "PETR4",
    "nome": "Petrobras PN"
  },
  "fundamentals": {
    "ultimo_trimestre": {
      "data": "2024-01-15",
      "receita_liquida": 125000000000.00,
      "ebitda": 45000000000.00,
      "lucro_liquido": 18000000000.00,
      "patrimonio_liquido": 350000000000.00,
      "divida_total": 280000000000.00
    },
    "indicadores": {
      "pe_ratio": 8.5,
      "pb_ratio": 1.2,
      "ev_ebitda": 6.8,
      "roe": 0.185,
      "roa": 0.085,
      "margem_ebitda": 0.36,
      "margem_liquida": 0.144,
      "payout_ratio": 0.45,
      "dividend_yield": 0.042
    },
    "crescimento": {
      "receita_12m": 0.15,
      "lucro_12m": 0.25,
      "ebitda_12m": 0.20
    }
  }
}
```

### 5. Análise de Notícias

#### GET /news/assets/{code}
**Headers:** `Authorization: Bearer {token}`

**Query Parameters:**
- `limit`: Número de notícias (default: 10)
- `sentimento`: Filtro por sentimento (POSITIVO, NEUTRO, NEGATIVO)
- `data_inicio`: Data de início (YYYY-MM-DD)
- `data_fim`: Data de fim (YYYY-MM-DD)

**Response:**
```json
{
  "asset": {
    "codigo": "PETR4",
    "nome": "Petrobras PN"
  },
  "noticias": [
    {
      "id": "news-123",
      "titulo": "Petrobras anuncia novo plano de investimento em energia renovável",
      "fonte": "Reuters",
      "data_publicacao": "2024-01-15T08:00:00Z",
      "sentimento_score": 0.8,
      "impacto_mercado": "POSITIVO",
      "confianca_sentimento": 0.85,
      "resumo": "A Petrobras anunciou hoje um plano de investimento de R$ 50 bilhões em projetos de energia renovável...",
      "tags": ["Energia Renovável", "Investimento", "Sustentabilidade"]
    }
  ],
  "resumo_sentimento": {
    "score_geral": 0.65,
    "total_noticias": 15,
    "distribuicao": {
      "positivo": 8,
      "neutro": 5,
      "negativo": 2
    }
  }
}
```

### 6. Feedback e Avaliações

#### POST /feedback/recommendations/{id}
**Headers:** `Authorization: Bearer {token}`

**Request:**
```json
{
  "rating": 5,
  "utilidade": "MUITO_UTIL",
  "acao_tomada": "COMPROU",
  "resultado": "POSITIVO",
  "comentario": "Excelente recomendação, lucro de 15% em 3 meses",
  "tempo_para_resultado": 90,
  "satisfacao_geral": 5
}
```

#### GET /feedback/recommendations/{id}
**Headers:** `Authorization: Bearer {token}`

**Response:**
```json
{
  "recommendation_id": "rec-123",
  "feedback": {
    "rating": 5,
    "utilidade": "MUITO_UTIL",
    "acao_tomada": "COMPROU",
    "resultado": "POSITIVO",
    "comentario": "Excelente recomendação, lucro de 15% em 3 meses",
    "tempo_para_resultado": 90,
    "satisfacao_geral": 5,
    "data_feedback": "2024-01-15T10:30:00Z"
  }
}
```

## WebSocket para Tempo Real

### 1. Conexão

```javascript
const ws = new WebSocket('wss://api.exemplo.com/ws');

ws.onopen = function() {
  console.log('Conectado ao WebSocket');
  
  // Autenticar
  ws.send(JSON.stringify({
    type: 'AUTH',
    token: 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...'
  }));
  
  // Inscrever em atualizações de ativos
  ws.send(JSON.stringify({
    type: 'SUBSCRIBE',
    channel: 'market_data',
    assets: ['PETR4', 'VALE3', 'ITUB4']
  }));
};
```

### 2. Tipos de Mensagens

#### Atualização de Preço
```json
{
  "type": "PRICE_UPDATE",
  "asset": "PETR4",
  "data": {
    "preco": 33.20,
    "variacao_percentual": 0.023,
    "volume": 1500000,
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

#### Nova Recomendação
```json
{
  "type": "NEW_RECOMMENDATION",
  "data": {
    "id": "rec-124",
    "asset": "VALE3",
    "operacao": "COMPRA",
    "confianca": 0.78,
    "timestamp": "2024-01-15T10:35:00Z"
  }
}
```

#### Alerta de Mercado
```json
{
  "type": "MARKET_ALERT",
  "severity": "WARNING",
  "message": "Alta volatilidade detectada no setor de energia",
  "assets_afetados": ["PETR4", "PETR3"],
  "timestamp": "2024-01-15T10:40:00Z"
}
```

## Interface Web

### 1. Dashboard Principal

#### Componentes Principais
- **Header**: Navegação, perfil do usuário, notificações
- **Sidebar**: Menu lateral com funcionalidades
- **Content Area**: Área principal de conteúdo
- **Footer**: Links úteis e informações legais

#### Layout Responsivo
- **Desktop**: Layout completo com sidebar
- **Tablet**: Sidebar colapsável
- **Mobile**: Menu hambúrguer e layout vertical

### 2. Páginas Principais

#### Dashboard
- **Resumo de Portfolio**: Posições atuais e performance
- **Recomendações Ativas**: Status das recomendações
- **Métricas de Mercado**: Índices e tendências
- **Alertas**: Notificações importantes

#### Recomendações
- **Lista de Recomendações**: Histórico e status
- **Detalhes da Recomendação**: Análise completa
- **Filtros e Busca**: Encontrar recomendações específicas
- **Ações**: Executar, cancelar ou modificar

#### Portfolio
- **Posições Atuais**: Ativos e quantidades
- **Performance**: Retorno e evolução temporal
- **Alocação**: Distribuição por setor e perfil
- **Recomendações**: Sugestões para o portfolio

#### Perfil
- **Informações Pessoais**: Dados cadastrais
- **Preferências de Investimento**: Perfil de risco e objetivos
- **Metas Financeiras**: Objetivos e progresso
- **Configurações**: Notificações e privacidade

### 3. Componentes Reutilizáveis

#### Card de Ativo
```javascript
const AssetCard = ({ asset, recommendation, onAction }) => {
  return (
    <div className="asset-card">
      <div className="asset-header">
        <h3>{asset.codigo}</h3>
        <span className="asset-name">{asset.nome}</span>
      </div>
      
      <div className="asset-price">
        <span className="current-price">R$ {asset.preco_atual}</span>
        <span className={`variation ${asset.variacao >= 0 ? 'positive' : 'negative'}`}>
          {asset.variacao >= 0 ? '+' : ''}{asset.variacao}%
        </span>
      </div>
      
      {recommendation && (
        <div className="recommendation">
          <span className={`operation ${recommendation.operacao.toLowerCase()}`}>
            {recommendation.operacao}
          </span>
          <span className="confidence">{recommendation.confianca}%</span>
        </div>
      )}
      
      <div className="asset-actions">
        <button onClick={() => onAction('view', asset)}>Ver Detalhes</button>
        <button onClick={() => onAction('trade', asset)}>Negociar</button>
      </div>
    </div>
  );
};
```

#### Gráfico de Performance
```javascript
const PerformanceChart = ({ data, period }) => {
  const options = {
    chart: {
      type: 'line',
      height: 300
    },
    series: [{
      name: 'Performance',
      data: data.map(d => d.value)
    }],
    xaxis: {
      categories: data.map(d => d.date)
    },
    yaxis: {
      labels: {
        formatter: (value) => `${value}%`
      }
    }
  };
  
  return (
    <div className="performance-chart">
      <ReactApexChart options={options} series={options.series} />
    </div>
  );
};
```

## Documentação da API

### 1. Swagger/OpenAPI

#### Configuração
```python
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

app = FastAPI(
    title="Sistema de Recomendações de Investimento",
    description="API para recomendações de ativos usando agentes de IA",
    version="1.0.0"
)

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title="Sistema de Recomendações de Investimento",
        version="1.0.0",
        description="API completa para o sistema de recomendações",
        routes=app.routes,
    )
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi
```

#### Endpoint de Documentação
- **Swagger UI**: `/docs`
- **ReDoc**: `/redoc`
- **OpenAPI JSON**: `/openapi.json`

### 2. Exemplos de Uso

#### Python
```python
import requests
import json

# Autenticação
auth_response = requests.post('https://api.exemplo.com/auth/login', json={
    'email': 'usuario@exemplo.com',
    'password': 'senha123'
})

token = auth_response.json()['access_token']
headers = {'Authorization': f'Bearer {token}'}

# Gerar recomendação
rec_response = requests.post('https://api.exemplo.com/recommendations/generate', 
    headers=headers,
    json={
        'asset_codes': ['PETR4', 'VALE3'],
        'perfil_risco': 'MODERADO',
        'horizonte_temporal': 'MEDIO'
    }
)

recommendations = rec_response.json()
print(json.dumps(recommendations, indent=2))
```

#### JavaScript
```javascript
// Autenticação
const authResponse = await fetch('https://api.exemplo.com/auth/login', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    email: 'usuario@exemplo.com',
    password: 'senha123'
  })
});

const authData = await authResponse.json();
const token = authData.access_token;

// Gerar recomendação
const recResponse = await fetch('https://api.exemplo.com/recommendations/generate', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${token}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    asset_codes: ['PETR4', 'VALE3'],
    perfil_risco: 'MODERADO',
    horizonte_temporal: 'MEDIO'
  })
});

const recommendations = await recResponse.json();
console.log(recommendations);
```

## Considerações de Segurança

### 1. Autenticação

- **JWT Tokens**: Tokens de acesso seguros
- **Refresh Tokens**: Renovação automática de sessões
- **Rate Limiting**: Limitação de requisições por usuário
- **IP Whitelisting**: Restrição de acesso por IP

### 2. Autorização

- **RBAC**: Controle de acesso baseado em roles
- **Scopes**: Permissões granulares por endpoint
- **Audit Logs**: Rastreamento de todas as ações
- **Session Management**: Gerenciamento seguro de sessões

### 3. Proteção de Dados

- **HTTPS**: Criptografia em trânsito
- **Input Validation**: Validação rigorosa de entrada
- **SQL Injection Protection**: Prevenção de ataques
- **XSS Protection**: Proteção contra cross-site scripting

## Monitoramento e Métricas

### 1. Métricas de API

- **Response Time**: Tempo de resposta por endpoint
- **Throughput**: Requisições por segundo
- **Error Rate**: Taxa de erro por endpoint
- **Availability**: Uptime da API

### 2. Alertas

- **High Latency**: Tempo de resposta alto
- **High Error Rate**: Taxa de erro elevada
- **Rate Limit Exceeded**: Limite de requisições excedido
- **Authentication Failures**: Falhas de autenticação

### 3. Logs

- **Access Logs**: Todas as requisições
- **Error Logs**: Erros e exceções
- **Performance Logs**: Métricas de performance
- **Security Logs**: Eventos de segurança 