# Métricas e Sistema de Avaliação

## Visão Geral

O sistema de métricas e avaliação é fundamental para medir a performance dos agentes de IA, a qualidade das recomendações e a satisfação dos usuários. Este sistema permite o aprendizado contínuo e a melhoria das estratégias de investimento.

## Como Confiar em uma Recomendação

### 1. Transparência e Explicabilidade

#### Justificativa Detalhada
- **Análise Fundamentalista**: Indicadores financeiros e métricas de valor
- **Análise Técnica**: Padrões de preço, indicadores e tendências
- **Análise de Sentimento**: Impacto de notícias e eventos de mercado
- **Consenso dos Agentes**: Como cada agente avalia o ativo

#### Histórico de Performance
- **Taxa de Acerto**: Percentual de recomendações que geraram lucro
- **Retorno Médio**: Performance histórica das recomendações
- **Drawdown Máximo**: Maior perda em sequência
- **Sharpe Ratio**: Retorno ajustado ao risco

### 2. Fatores de Confiança

#### Score de Confiança
```python
def calcular_confianca_recomendacao(self, recomendacao: Dict) -> float:
    confianca = 0.0
    
    # Performance histórica do agente (40%)
    confianca += recomendacao['performance_agente'] * 0.4
    
    # Consenso entre agentes (25%)
    confianca += recomendacao['consenso_agentes'] * 0.25
    
    # Qualidade dos dados (20%)
    confianca += recomendacao['qualidade_dados'] * 0.2
    
    # Estabilidade do mercado (15%)
    confianca += recomendacao['estabilidade_mercado'] * 0.15
    
    return min(confianca, 1.0)
```

#### Indicadores de Qualidade
- **Freshness dos Dados**: Quão recentes são as informações
- **Cobertura de Fontes**: Diversidade de fontes consultadas
- **Consistência**: Coerência entre diferentes análises
- **Volatilidade**: Estabilidade do ativo e do mercado

## Métricas de Performance dos Agentes

### 1. Métricas de Precisão

#### Taxa de Acerto (Accuracy)
```python
def calcular_taxa_acerto(self, agente_id: str, periodo_dias: int = 365) -> float:
    """
    Calcula a taxa de acerto das recomendações de um agente
    """
    recomendacoes = self.buscar_recomendacoes_agente(agente_id, periodo_dias)
    
    acertos = 0
    total = len(recomendacoes)
    
    for rec in recomendacoes:
        if rec['resultado'] == 'POSITIVO':
            acertos += 1
    
    return acertos / total if total > 0 else 0.0
```

#### Precisão por Tipo de Operação
- **Compra**: Acertos em recomendações de compra
- **Venda**: Acertos em recomendações de venda
- **Neutro**: Manutenção de posições neutras

#### Precisão por Perfil de Risco
- **Conservador**: Performance para usuários de baixo risco
- **Moderado**: Performance para usuários de risco médio
- **Sofisticado**: Performance para usuários de alto risco

### 2. Métricas de Retorno

#### Retorno Total
```python
def calcular_retorno_total(self, recomendacao_id: str) -> Dict:
    """
    Calcula o retorno total de uma recomendação
    """
    recomendacao = self.buscar_recomendacao(recomendacao_id)
    preco_inicial = recomendacao['preco_recomendacao']
    preco_final = recomendacao['preco_atual']
    
    retorno_absoluto = preco_final - preco_inicial
    retorno_percentual = (preco_final - preco_inicial) / preco_inicial
    
    return {
        'retorno_absoluto': retorno_absoluto,
        'retorno_percentual': retorno_percentual,
        'preco_inicial': preco_inicial,
        'preco_final': preco_final
    }
```

#### Retorno Ajustado ao Risco
- **Sharpe Ratio**: Retorno excessivo por unidade de risco
- **Sortino Ratio**: Retorno excessivo por downside risk
- **Calmar Ratio**: Retorno anualizado por drawdown máximo

#### Retorno por Horizonte Temporal
- **Curto Prazo**: 1-3 meses
- **Médio Prazo**: 3-12 meses
- **Longo Prazo**: 12+ meses

### 3. Métricas de Risco

#### Volatilidade
```python
def calcular_volatilidade(self, asset_id: str, periodo_dias: int = 252) -> float:
    """
    Calcula a volatilidade anualizada de um ativo
    """
    precos = self.buscar_historico_precos(asset_id, periodo_dias)
    retornos = []
    
    for i in range(1, len(precos)):
        retorno = (precos[i] - precos[i-1]) / precos[i-1]
        retornos.append(retorno)
    
    media_retornos = np.mean(retornos)
    variancia = np.var(retornos)
    volatilidade = np.sqrt(variancia * 252)  # Anualização
    
    return volatilidade
```

#### Drawdown
- **Drawdown Máximo**: Maior perda em sequência
- **Drawdown Médio**: Perda média em períodos negativos
- **Duração do Drawdown**: Tempo para recuperação

#### Value at Risk (VaR)
- **VaR 95%**: Perda máxima esperada com 95% de confiança
- **VaR 99%**: Perda máxima esperada com 99% de confiança
- **Expected Shortfall**: Perda média quando excede o VaR

## Sistema de Feedback dos Usuários

### 1. Estrutura do Feedback

#### Avaliação Quantitativa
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

#### Avaliação Qualitativa
- **Comentários**: Feedback textual detalhado
- **Categorização**: Classificação automática do feedback
- **Sentimento**: Análise de sentimento do comentário

### 2. Coleta de Feedback

#### Momentos de Coleta
- **Após Recomendação**: Feedback imediato sobre qualidade
- **Durante Execução**: Feedback sobre processo de execução
- **Após Resultado**: Feedback sobre resultado final
- **Periódico**: Avaliação geral do serviço

#### Incentivos para Feedback
- **Gamificação**: Pontos e rankings
- **Personalização**: Melhorias baseadas no feedback
- **Transparência**: Acesso aos resultados agregados

### 3. Processamento do Feedback

#### Análise de Sentimento
```python
def analisar_sentimento_feedback(self, comentario: str) -> Dict:
    """
    Analisa o sentimento de um comentário de feedback
    """
    # Análise usando NLP
    sentimento = self.nlp_analyzer.analyze(comentario)
    
    return {
        'score_sentimento': sentimento['score'],
        'polaridade': sentimento['polarity'],
        'confianca': sentimento['confidence'],
        'topics': sentimento['topics'],
        'emotions': sentimento['emotions']
    }
```

#### Categorização Automática
- **Tipo de Feedback**: Sugestão, elogio, crítica, dúvida
- **Área Afetada**: Interface, recomendações, suporte, dados
- **Prioridade**: Baixa, média, alta, crítica

## Métricas de Negócio

### 1. Engajamento dos Usuários

#### Atividade dos Usuários
- **Usuários Ativos Diários (DAU)**: Usuários únicos por dia
- **Usuários Ativos Mensais (MAU)**: Usuários únicos por mês
- **Retenção**: Percentual de usuários que retornam
- **Churn Rate**: Taxa de abandono

#### Uso do Sistema
- **Recomendações Solicitadas**: Total por período
- **Recomendações Executadas**: Conversão de recomendações
- **Tempo de Sessão**: Duração média das sessões
- **Frequência de Uso**: Quantas vezes por semana/mês

### 2. Performance Financeira

#### ROI do Sistema
- **Retorno das Recomendações**: Performance agregada
- **Valor Gerado**: Lucro total para os usuários
- **Taxa de Sucesso**: Percentual de operações lucrativas
- **Performance vs Benchmark**: Comparação com índices de mercado

#### Eficiência Operacional
- **Custo por Recomendação**: Custo operacional por recomendação
- **Tempo de Processamento**: Latência do sistema
- **Disponibilidade**: Uptime do sistema
- **Escalabilidade**: Capacidade de crescimento

## Dashboard de Métricas

### 1. Dashboard Executivo

#### Visão Geral
- **Total de Usuários**: Crescimento e retenção
- **Performance Geral**: Métricas agregadas do sistema
- **Alertas**: Problemas críticos e warnings
- **Tendências**: Evolução das métricas ao longo do tempo

#### KPIs Principais
- **Taxa de Conversão**: Recomendações executadas
- **Satisfação do Usuário**: Rating médio
- **Performance dos Agentes**: Acurácia e retorno
- **Disponibilidade**: Uptime e performance

### 2. Dashboard Operacional

#### Performance dos Agentes
- **Métricas por Agente**: Acurácia, retorno, confiança
- **Comparação entre Agentes**: Análise competitiva
- **Evolução Temporal**: Melhoria ao longo do tempo
- **Alertas de Performance**: Degradação detectada

#### Qualidade dos Dados
- **Freshness**: Atualidade dos dados de mercado
- **Cobertura**: Percentual de ativos cobertos
- **Precisão**: Qualidade das informações
- **Latência**: Tempo de atualização

### 3. Dashboard de Usuários

#### Comportamento dos Usuários
- **Perfis de Uso**: Padrões de utilização
- **Feedback**: Avaliações e comentários
- **Retenção**: Análise de churn
- **Satisfação**: Métricas de satisfação

#### Performance Individual
- **Retorno Pessoal**: Performance das recomendações
- **Adoção**: Uso das funcionalidades
- **Engajamento**: Frequência de uso
- **Satisfação**: Rating individual

## Relatórios Automatizados

### 1. Relatório Diário

#### Resumo Executivo
- **Métricas Principais**: KPIs do dia
- **Alertas**: Problemas detectados
- **Tendências**: Comparação com dias anteriores
- **Ações Recomendadas**: Próximos passos

#### Detalhamento Técnico
- **Performance dos Agentes**: Métricas detalhadas
- **Qualidade dos Dados**: Status das fontes
- **Erros e Exceções**: Problemas técnicos
- **Performance do Sistema**: Latência e disponibilidade

### 2. Relatório Semanal

#### Análise de Tendências
- **Evolução das Métricas**: Comparação semanal
- **Padrões de Uso**: Comportamento dos usuários
- **Performance dos Agentes**: Melhorias e degradações
- **Análise de Feedback**: Sentimento dos usuários

#### Recomendações de Melhoria
- **Otimizações**: Sugestões técnicas
- **Novas Funcionalidades**: Baseadas no feedback
- **Ajustes de Parâmetros**: Para os agentes
- **Planejamento**: Próximas iterações

### 3. Relatório Mensal

#### Análise de Negócio
- **Crescimento**: Métricas de expansão
- **Retenção**: Análise de churn
- **Satisfação**: Evolução da satisfação
- **ROI**: Retorno sobre investimento

#### Planejamento Estratégico
- **Objetivos**: Metas para o próximo mês
- **Recursos**: Necessidades de infraestrutura
- **Riscos**: Identificação de ameaças
- **Oportunidades**: Áreas de crescimento

## Implementação Técnica

### 1. Coleta de Métricas

#### Instrumentação do Código
```python
import time
from functools import wraps
from typing import Dict, Any

def medir_performance(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        start_memory = psutil.Process().memory_info().rss
        
        try:
            result = func(*args, **kwargs)
            
            # Registrar métricas de sucesso
            self.metrics.record_success(
                function_name=func.__name__,
                execution_time=time.time() - start_time,
                memory_used=psutil.Process().memory_info().rss - start_memory
            )
            
            return result
            
        except Exception as e:
            # Registrar métricas de erro
            self.metrics.record_error(
                function_name=func.__name__,
                error_type=type(e).__name__,
                error_message=str(e)
            )
            raise
    
    return wrapper
```

#### Métricas em Tempo Real
- **Prometheus**: Coleta de métricas customizadas
- **Grafana**: Visualização e alertas
- **StatsD**: Métricas de aplicação
- **Custom Metrics**: Métricas específicas do domínio

### 2. Armazenamento e Análise

#### Time Series Database
- **InfluxDB**: Para métricas de tempo
- **TimescaleDB**: Extensão do PostgreSQL para time series
- **ClickHouse**: Para análise de grandes volumes

#### Processamento de Dados
- **Apache Kafka**: Stream de métricas
- **Apache Spark**: Processamento em lote
- **Python/Pandas**: Análise e agregação

### 3. Visualização e Alertas

#### Dashboards Interativos
- **Grafana**: Dashboards principais
- **Kibana**: Análise de logs
- **Custom Dashboards**: Dashboards específicos do domínio

#### Sistema de Alertas
- **Prometheus AlertManager**: Alertas técnicos
- **PagerDuty**: Notificações críticas
- **Slack/Email**: Notificações de equipe
- **Webhooks**: Integração com sistemas externos

## Considerações de Performance

### 1. Otimização de Coleta

- **Sampling**: Reduzir volume de métricas
- **Agregação**: Pré-calcular métricas comuns
- **Cache**: Armazenar métricas frequentemente acessadas
- **Batch Processing**: Processar métricas em lotes

### 2. Escalabilidade

- **Particionamento**: Dividir dados por tempo/agente
- **Sharding**: Distribuir carga entre instâncias
- **CDN**: Cache de dashboards estáticos
- **Load Balancing**: Distribuir requisições de métricas

### 3. Retenção e Arquivamento

- **Política de Retenção**: Definir períodos de armazenamento
- **Compressão**: Reduzir espaço de armazenamento
- **Arquivamento**: Mover dados antigos para storage barato
- **Backup**: Estratégias de backup das métricas 