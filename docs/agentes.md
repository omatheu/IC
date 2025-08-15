# Especificação dos Agentes de IA

## Visão Geral dos Agentes

O sistema utiliza uma arquitetura multi-agente onde cada agente possui responsabilidades específicas e trabalha de forma colaborativa para gerar recomendações de investimento personalizadas e confiáveis.

## Agente Base (AgenteBase)

### Responsabilidades
- Interface comum para todos os agentes
- Métodos padrão de recomendação
- Validação de dados de entrada
- Tratamento de erros padronizado

### Interface
```python
class AgenteBase:
    def recomendar(self, dados: Dict) -> List[Dict]
    def validar_dados(self, dados: Dict) -> bool
    def calcular_confianca(self, dados: Dict) -> float
    def registrar_decisao(self, decisao: Dict) -> None
```

## Agente Conservador

### Perfil de Risco
- **Tolerância ao Risco**: Baixa
- **Horizonte Temporal**: Curto a médio prazo (1-12 meses)
- **Objetivo**: Preservação de capital com ganhos modestos

### Estratégia de Investimento
- **Foco**: Ações blue-chip, dividendos, estabilidade
- **Critérios**:
  - Dividend Yield > 3%
  - Beta < 0.8
  - Payout Ratio < 60%
  - Dívida/EBITDA < 2.0
  - ROE > 12%

### Algoritmo de Recomendação
```python
def calcular_score_conservador(self, ativo: Dict) -> float:
    score = 0.0
    
    # Análise de dividendos (40% do score)
    if ativo['dividend_yield'] > 0.05:
        score += 0.4
    elif ativo['dividend_yield'] > 0.03:
        score += 0.2
    
    # Análise de volatilidade (30% do score)
    if ativo['beta'] < 0.6:
        score += 0.3
    elif ativo['beta'] < 0.8:
        score += 0.15
    
    # Análise fundamentalista (30% do score)
    if ativo['roe'] > 0.15:
        score += 0.3
    elif ativo['roe'] > 0.12:
        score += 0.15
    
    return score
```

## Agente Moderado

### Perfil de Risco
- **Tolerância ao Risco**: Média
- **Horizonte Temporal**: Médio prazo (6-24 meses)
- **Objetivo**: Crescimento equilibrado com controle de risco

### Estratégia de Investimento
- **Foco**: Crescimento sustentável, valor, momentum
- **Critérios**:
  - P/E < 20
  - PEG < 1.5
  - ROE > 15%
  - Crescimento de receita > 10%
  - Margem EBITDA > 15%

### Algoritmo de Recomendação
```python
def calcular_score_moderado(self, ativo: Dict) -> float:
    score = 0.0
    
    # Análise de valor (35% do score)
    if ativo['pe_ratio'] < 15:
        score += 0.35
    elif ativo['pe_ratio'] < 20:
        score += 0.175
    
    # Análise de crescimento (35% do score)
    if ativo['revenue_growth'] > 0.15:
        score += 0.35
    elif ativo['revenue_growth'] > 0.10:
        score += 0.175
    
    # Análise de qualidade (30% do score)
    if ativo['roe'] > 0.20:
        score += 0.3
    elif ativo['roe'] > 0.15:
        score += 0.15
    
    return score
```

## Agente Sofisticado

### Perfil de Risco
- **Tolerância ao Risco**: Alta
- **Horizonte Temporal**: Longo prazo (12+ meses)
- **Objetivo**: Máximo crescimento com aceitação de volatilidade

### Estratégia de Investimento
- **Foco**: Crescimento agressivo, inovação, setores emergentes
- **Critérios**:
  - Crescimento de receita > 25%
  - ROE > 20%
  - Margem EBITDA > 20%
  - Market Cap < $10B (small/mid cap)
  - Setor em crescimento > 15% ao ano

### Algoritmo de Recomendação
```python
def calcular_score_sofisticado(self, ativo: Dict) -> float:
    score = 0.0
    
    # Análise de crescimento (40% do score)
    if ativo['revenue_growth'] > 0.30:
        score += 0.4
    elif ativo['revenue_growth'] > 0.25:
        score += 0.2
    
    # Análise de setor (30% do score)
    if ativo['sector_growth'] > 0.20:
        score += 0.3
    elif ativo['sector_growth'] > 0.15:
        score += 0.15
    
    # Análise de inovação (30% do score)
    if ativo['r_d_intensity'] > 0.10:
        score += 0.3
    elif ativo['r_d_intensity'] > 0.05:
        score += 0.15
    
    return score
```

## Agente de Notícias

### Responsabilidades
- Coleta de notícias de múltiplas fontes
- Análise de sentimento (sentiment analysis)
- Classificação de impacto no mercado
- Detecção de eventos críticos

### Fontes de Dados
- **APIs de Notícias**: NewsAPI, Reuters, Bloomberg
- **Redes Sociais**: Twitter, LinkedIn
- **Relatórios**: Earnings calls, relatórios trimestrais
- **Regulamentações**: Mudanças na legislação

### Algoritmo de Análise
```python
def analisar_impacto_noticia(self, noticia: Dict) -> Dict:
    impacto = {
        'score_sentimento': 0.0,
        'impacto_mercado': 'NEUTRO',
        'confianca': 0.0,
        'setores_afetados': [],
        'acoes_afetadas': []
    }
    
    # Análise de sentimento usando NLP
    impacto['score_sentimento'] = self.analisar_sentimento(noticia['texto'])
    
    # Classificação de impacto
    if impacto['score_sentimento'] > 0.6:
        impacto['impacto_mercado'] = 'POSITIVO'
    elif impacto['score_sentimento'] < -0.6:
        impacto['impacto_mercado'] = 'NEGATIVO'
    
    # Detecção de setores e ações mencionadas
    impacto['setores_afetados'] = self.extrair_setores(noticia['texto'])
    impacto['acoes_afetadas'] = self.extrair_acoes(noticia['texto'])
    
    return impacto
```

## Agente Formatador

### Responsabilidades
- Consolidação de recomendações dos agentes
- Formatação para diferentes interfaces
- Geração de relatórios personalizados
- Explicabilidade das decisões

### Estrutura de Resposta
```json
{
  "recomendacao": {
    "acao": "PETR4",
    "operacao": "COMPRA",
    "confianca": 0.85,
    "justificativa": "Análise técnica e fundamentalista favorável",
    "riscos": ["Volatilidade do setor", "Dependência do preço do petróleo"],
    "horizonte_temporal": "6-12 meses",
    "preco_alvo": 32.50,
    "stop_loss": 28.00
  },
  "analise_agentes": {
    "conservador": {"score": 0.7, "recomendacao": "NEUTRO"},
    "moderado": {"score": 0.8, "recomendacao": "COMPRA"},
    "sofisticado": {"score": 0.9, "recomendacao": "COMPRA FORTE"}
  },
  "fatores_mercado": {
    "sentimento_noticias": 0.6,
    "tendencia_setorial": "ALTA",
    "volatilidade_mercado": "MEDIA"
  }
}
```

## Agente Supervisor

### Responsabilidades
- Coordenação entre todos os agentes
- Balanceamento de pesos das recomendações
- Resolução de conflitos entre agentes
- Aprendizado contínuo baseado em feedback

### Algoritmo de Consenso
```python
def calcular_recomendacao_final(self, recomendacoes: List[Dict]) -> Dict:
    # Pesos baseados no histórico de acerto de cada agente
    pesos = {
        'conservador': 0.25,
        'moderado': 0.35,
        'sofisticado': 0.40
    }
    
    # Cálculo da recomendação ponderada
    score_final = 0.0
    for agente, recomendacao in recomendacoes.items():
        score_final += recomendacao['score'] * pesos[agente]
    
    # Ajuste baseado em fatores de mercado
    score_final = self.ajustar_por_mercado(score_final)
    
    # Decisão final
    if score_final > 0.7:
        operacao = "COMPRA"
    elif score_final < 0.3:
        operacao = "VENDA"
    else:
        operacao = "NEUTRO"
    
    return {
        'operacao': operacao,
        'confianca': score_final,
        'score_detalhado': recomendacoes
    }
```

## Comunicação Entre Agentes

### Protocolo de Mensagens
```json
{
  "message_id": "uuid",
  "timestamp": "2024-01-15T10:30:00Z",
  "sender": "agente_conservador",
  "recipient": "agente_supervisor",
  "message_type": "RECOMENDACAO",
  "payload": {
    "acao": "PETR4",
    "score": 0.75,
    "justificativa": "Dividendos atrativos e baixa volatilidade"
  }
}
```

### Padrões de Comunicação
- **Síncrono**: Para operações críticas e tempo real
- **Assíncrono**: Para processamento em lote e análises complexas
- **Broadcast**: Para notificações de mercado e eventos críticos

## Aprendizado e Adaptação

### Mecanismos de Aprendizado
- **Reinforcement Learning**: Baseado no feedback dos usuários
- **Online Learning**: Atualização contínua dos modelos
- **Ensemble Methods**: Combinação dinâmica de estratégias

### Métricas de Performance
- **Precisão**: Acerto das recomendações
- **Retorno**: Performance dos ativos recomendados
- **Sharpe Ratio**: Retorno ajustado ao risco
- **Drawdown**: Máxima perda em sequência 