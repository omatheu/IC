# Sistema de Logs e Rastreabilidade

## Visão Geral

O sistema de logs implementa uma estratégia abrangente de rastreabilidade que permite monitorar, auditar e analisar todos os eventos críticos do sistema, desde recomendações de investimento até operações administrativas.

## Objetivos do Sistema de Logs

### 1. Rastreabilidade Completa
- **Auditoria**: Rastrear todas as ações dos usuários e agentes
- **Compliance**: Atender requisitos regulatórios financeiros
- **Debugging**: Facilitar identificação e resolução de problemas
- **Análise**: Fornecer insights para melhorias do sistema

### 2. Eventos Críticos Monitorados
- Recomendações de investimento
- Alterações de perfil de usuário
- Acessos ao sistema
- Operações de mercado
- Erros e exceções
- Performance de agentes

## Arquitetura do Sistema de Logs

### 1. Camadas de Logging

```
Aplicação → Logger → Formatter → Handler → Storage
    ↓           ↓         ↓         ↓         ↓
  Eventos   Estrutura   Formato   Destino   Persistência
```

### 2. Componentes Principais

- **Logger**: Captura eventos da aplicação
- **Formatter**: Estrutura e formata as mensagens
- **Handler**: Define destinos dos logs
- **Storage**: Armazena logs para análise
- **Analyzer**: Processa e analisa logs

## Estrutura dos Logs

### 1. Formato Padrão (JSON)

```json
{
  "timestamp": "2024-01-15T10:30:00.123Z",
  "level": "INFO",
  "trace_id": "550e8400-e29b-41d4-a716-446655440000",
  "span_id": "550e8400-e29b-41d4-a716-446655440001",
  "logger": "agente.conservador",
  "message": "Recomendação gerada com sucesso",
  "user_id": "user-123",
  "session_id": "session-456",
  "ip_address": "192.168.1.100",
  "user_agent": "Mozilla/5.0...",
  "context": {
    "asset_code": "PETR4",
    "perfil_risco": "CONSERVADOR",
    "confianca": 0.85,
    "operacao": "COMPRA"
  },
  "performance": {
    "tempo_processamento_ms": 125,
    "memoria_utilizada_mb": 45.2
  },
  "metadata": {
    "versao": "1.2.0",
    "ambiente": "production",
    "regiao": "us-east-1"
  }
}
```

### 2. Níveis de Log

#### DEBUG
- Informações detalhadas para desenvolvimento
- Dados intermediários de processamento
- Valores de variáveis e parâmetros

#### INFO
- Eventos normais do sistema
- Confirmações de operações
- Métricas de performance

#### WARNING
- Situações que podem causar problemas
- Degradação de performance
- Dados incompletos ou suspeitos

#### ERROR
- Erros que impedem operação normal
- Falhas em integrações externas
- Exceções não tratadas

#### CRITICAL
- Falhas que comprometem o sistema
- Perda de dados ou integridade
- Problemas de segurança

## Categorias de Eventos

### 1. Eventos de Usuário

#### Autenticação e Autorização
```json
{
  "categoria": "AUTH",
  "evento": "LOGIN_SUCCESS",
  "user_id": "user-123",
  "ip_address": "192.168.1.100",
  "user_agent": "Mozilla/5.0...",
  "dados_adicionais": {
    "metodo_autenticacao": "JWT",
    "duracao_sessao": 3600
  }
}
```

#### Alterações de Perfil
```json
{
  "categoria": "USER_PROFILE",
  "evento": "PROFILE_UPDATE",
  "user_id": "user-123",
  "dados_adicionais": {
    "campo_alterado": "perfil_risco",
    "valor_anterior": "CONSERVADOR",
    "valor_novo": "MODERADO",
    "motivo": "Alteração de objetivos financeiros"
  }
}
```

### 2. Eventos de Recomendação

#### Geração de Recomendação
```json
{
  "categoria": "RECOMMENDATION",
  "evento": "RECOMMENDATION_GENERATED",
  "user_id": "user-123",
  "asset_id": "asset-456",
  "recommendation_id": "rec-789",
  "dados_adicionais": {
    "agente_principal": "CONSERVADOR",
    "confianca_geral": 0.85,
    "operacao": "COMPRA",
    "preco_alvo": 38.50,
    "stop_loss": 29.80
  }
}
```

#### Execução de Recomendação
```json
{
  "categoria": "RECOMMENDATION",
  "evento": "RECOMMENDATION_EXECUTED",
  "user_id": "user-123",
  "recommendation_id": "rec-789",
  "dados_adicionais": {
    "preco_execucao": 32.45,
    "quantidade": 100,
    "corretora": "XP Investimentos",
    "taxa_corretagem": 5.90
  }
}
```

### 3. Eventos de Agentes

#### Performance de Agentes
```json
{
  "categoria": "AGENT_PERFORMANCE",
  "evento": "AGENT_ANALYSIS_COMPLETED",
  "agente_tipo": "CONSERVADOR",
  "dados_adicionais": {
    "tempo_processamento_ms": 125,
    "memoria_utilizada_mb": 45.2,
    "acoes_analisadas": 150,
    "recomendacoes_geradas": 12,
    "acuracia_historica": 0.78
  }
}
```

#### Conflitos Entre Agentes
```json
{
  "categoria": "AGENT_CONFLICT",
  "evento": "AGENT_DISAGREEMENT",
  "asset_id": "asset-456",
  "dados_adicionais": {
    "agente_1": {
      "tipo": "CONSERVADOR",
      "recomendacao": "VENDA",
      "confianca": 0.75
    },
    "agente_2": {
      "tipo": "SOFISTICADO",
      "recomendacao": "COMPRA",
      "confianca": 0.80
    },
    "resolucao": "PESO_MAIORIA"
  }
}
```

### 4. Eventos de Mercado

#### Atualizações de Preço
```json
{
  "categoria": "MARKET_DATA",
  "evento": "PRICE_UPDATE",
  "asset_id": "asset-456",
  "dados_adicionais": {
    "preco_anterior": 32.40,
    "preco_novo": 32.45,
    "variacao_percentual": 0.015,
    "volume": 1500000,
    "timestamp_mercado": "2024-01-15T10:30:00Z"
  }
}
```

#### Eventos de Notícias
```json
{
  "categoria": "NEWS_ANALYSIS",
  "evento": "NEWS_IMPACT_ANALYZED",
  "news_id": "news-123",
  "asset_id": "asset-456",
  "dados_adicionais": {
    "sentimento_score": 0.6,
    "impacto_mercado": "POSITIVO",
    "confianca_sentimento": 0.85,
    "setores_afetados": ["Petróleo e Gás"],
    "acoes_afetadas": ["PETR4", "PETR3"]
  }
}
```

## Estratégias de Armazenamento

### 1. Armazenamento em Tempo Real

#### Elasticsearch
- **Propósito**: Busca e análise de logs
- **Retenção**: 30 dias
- **Índices**: Por data e categoria
- **Configuração**:
  ```yaml
  indices:
    - name: "logs-2024-01"
      retention: "30d"
      shards: 3
      replicas: 1
  ```

#### Redis (Cache)
- **Propósito**: Logs recentes e métricas
- **Retenção**: 24 horas
- **TTL**: Configurável por categoria
- **Uso**: Alertas em tempo real

### 2. Armazenamento de Longo Prazo

#### Data Warehouse
- **Propósito**: Análise histórica e relatórios
- **Retenção**: 7 anos (compliance financeiro)
- **Particionamento**: Por ano e mês
- **Compressão**: GZIP para economia de espaço

#### S3/Glacier
- **Propósito**: Backup e arquivamento
- **Retenção**: Indefinida
- **Custo**: Baixo para dados antigos
- **Acesso**: Sob demanda

## Sistema de Alertas

### 1. Alertas de Performance

#### Latência de Agentes
```yaml
alert: AgentLatencyHigh
expr: agent_processing_time_seconds > 5
for: 2m
labels:
  severity: warning
annotations:
  summary: "Agente {{ $labels.agent_type }} com latência alta"
  description: "Tempo de processamento: {{ $value }}s"
```

#### Taxa de Erro
```yaml
alert: AgentErrorRateHigh
expr: rate(agent_errors_total[5m]) > 0.1
for: 1m
labels:
  severity: critical
annotations:
  summary: "Taxa de erro alta no agente {{ $labels.agent_type }}"
  description: "Taxa de erro: {{ $value }}"
```

### 2. Alertas de Negócio

#### Falha em Recomendações
```yaml
alert: RecommendationGenerationFailed
expr: increase(recommendation_failures_total[5m]) > 10
for: 2m
labels:
  severity: critical
annotations:
  summary: "Falhas na geração de recomendações"
  description: "{{ $value }} falhas nos últimos 5 minutos"
```

#### Degradação de Performance
```yaml
alert: SystemPerformanceDegraded
expr: system_response_time_seconds > 2
for: 5m
labels:
  severity: warning
annotations:
  summary: "Performance do sistema degradada"
  description: "Tempo de resposta: {{ $value }}s"
```

## Análise e Relatórios

### 1. Dashboards de Monitoramento

#### Dashboard de Performance
- **Métricas de Agentes**: Tempo de processamento, acurácia
- **Métricas de Sistema**: Latência, throughput, disponibilidade
- **Métricas de Negócio**: Recomendações geradas, feedback positivo

#### Dashboard de Auditoria
- **Acessos de Usuários**: Login, logout, tentativas falhadas
- **Alterações de Dados**: Perfis, configurações, recomendações
- **Operações Críticas**: Execução de ordens, alterações de perfil

### 2. Relatórios Automatizados

#### Relatório Diário
- **Resumo de Eventos**: Total por categoria e nível
- **Performance**: Métricas de tempo de resposta
- **Alertas**: Eventos críticos e warnings

#### Relatório Semanal
- **Tendências**: Análise de padrões temporais
- **Análise de Erros**: Categorização e frequência
- **Recomendações**: Performance dos agentes

#### Relatório Mensal
- **Compliance**: Atendimento a requisitos regulatórios
- **Análise de Negócio**: Impacto das recomendações
- **Planejamento**: Capacidade e escalabilidade

## Compliance e Auditoria

### 1. Requisitos Regulatórios

#### LGPD (Lei Geral de Proteção de Dados)
- **Consentimento**: Rastreamento de consentimentos do usuário
- **Acesso**: Log de todos os acessos aos dados pessoais
- **Exclusão**: Rastreamento de solicitações de exclusão

#### Regulamentações Financeiras (CVM/BACEN)
- **Transparência**: Log de todas as recomendações
- **Conflitos de Interesse**: Rastreamento de relacionamentos
- **Performance**: Histórico de acertos e erros

### 2. Auditoria Externa

#### Logs de Auditoria
- **Imutabilidade**: Logs não podem ser alterados
- **Assinatura Digital**: Verificação de integridade
- **Retenção**: Período mínimo conforme regulamentação

#### Relatórios de Compliance
- **Acesso a Dados**: Quem acessou o quê e quando
- **Alterações**: Histórico de modificações
- **Violações**: Tentativas de acesso não autorizado

## Implementação Técnica

### 1. Configuração do Logger

```python
import logging
import json
from datetime import datetime
from typing import Dict, Any

class StructuredLogger:
    def __init__(self, name: str, level: str = "INFO"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, level.upper()))
        
        # Handler para console
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Handler para arquivo
        file_handler = logging.FileHandler(f"logs/{name}.log")
        file_handler.setLevel(logging.DEBUG)
        
        # Formatter JSON
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        console_handler.setFormatter(formatter)
        file_handler.setFormatter(formatter)
        
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
    
    def log_event(self, level: str, event: str, **kwargs):
        log_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": level.upper(),
            "event": event,
            **kwargs
        }
        
        if level.upper() == "DEBUG":
            self.logger.debug(json.dumps(log_data))
        elif level.upper() == "INFO":
            self.logger.info(json.dumps(log_data))
        elif level.upper() == "WARNING":
            self.logger.warning(json.dumps(log_data))
        elif level.upper() == "ERROR":
            self.logger.error(json.dumps(log_data))
        elif level.upper() == "CRITICAL":
            self.logger.critical(json.dumps(log_data))
```

### 2. Middleware de Logging

```python
from fastapi import Request, Response
import time
import uuid

async def logging_middleware(request: Request, call_next):
    # Gerar IDs únicos para rastreamento
    trace_id = str(uuid.uuid4())
    span_id = str(uuid.uuid4())
    
    # Adicionar IDs ao contexto da requisição
    request.state.trace_id = trace_id
    request.state.span_id = span_id
    
    # Log do início da requisição
    start_time = time.time()
    
    logger.info("Request started", extra={
        "trace_id": trace_id,
        "span_id": span_id,
        "method": request.method,
        "url": str(request.url),
        "client_ip": request.client.host,
        "user_agent": request.headers.get("user-agent")
    })
    
    # Processar requisição
    response = await call_next(request)
    
    # Log do fim da requisição
    process_time = time.time() - start_time
    
    logger.info("Request completed", extra={
        "trace_id": trace_id,
        "span_id": span_id,
        "status_code": response.status_code,
        "process_time_ms": process_time * 1000
    })
    
    return response
```

## Considerações de Performance

### 1. Otimizações de I/O

- **Logs Assíncronos**: Não bloquear operações principais
- **Buffer de Logs**: Agrupar múltiplas mensagens
- **Compressão**: Reduzir tamanho dos arquivos

### 2. Filtros e Sampling

- **Filtros por Nível**: Evitar logs desnecessários
- **Sampling**: Reduzir volume em produção
- **Rate Limiting**: Limitar frequência de logs

### 3. Monitoramento de Performance

- **Métricas de Logging**: Tempo de escrita, tamanho dos arquivos
- **Alertas de Capacidade**: Espaço em disco, performance
- **Auto-scaling**: Ajustar recursos conforme demanda 