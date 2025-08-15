# Sistema de Recomendação de Ativos com Agentes de IA

## Visão Geral

Este projeto implementa um sistema prototipal de recomendação de ativos de investimento utilizando agentes de inteligência artificial com perfis adversariais. O sistema combina análise técnica, análise fundamentalista e processamento de notícias para gerar recomendações personalizadas baseadas no perfil de risco do usuário.

## Características Principais

- **Agentes Adversariais**: Múltiplos perfis de agentes (conservador, moderado, sofisticado)
- **Análise de Mercado**: Consideração de tempo de oferta e impacto de notícias
- **Personalização**: Recomendações baseadas no perfil e metas do usuário
- **Rastreabilidade**: Sistema completo de logs e auditoria
- **Feedback Loop**: Avaliação contínua baseada no feedback dos usuários
- **Simulação**: Capacidade de simular oportunidades inéditas

## Estrutura do Projeto

```
agentes/
├── base.py              # Classe base para todos os agentes
├── conservador.py       # Agente com perfil conservador
├── moderado.py          # Agente com perfil moderado
├── sofisticado.py       # Agente com perfil sofisticado
├── noticias.py          # Agente de análise de notícias
├── formatter.py         # Agente formatador de respostas
└── supervisor.py        # Agente supervisor e coordenador

modelos/                 # Modelos de ML treinados
treinado/                # Scripts de treinamento
docs/                    # Documentação técnica
```

## Como Executar

1. Ativar o ambiente virtual: `source venv/bin/activate`
2. Instalar dependências: `pip install -r requirements.txt`
3. Executar o sistema: `python main.py`

## Documentação Técnica

- [Arquitetura do Sistema](arquitetura.md)
- [Especificação dos Agentes](agentes.md)
- [Modelo de Dados](modelo_dados.md)
- [API e Interfaces](api_interfaces.md)
- [Sistema de Logs](sistema_logs.md)
- [Métricas e Avaliação](metricas_avaliacao.md)
- [Guia de Implantação](implantacao.md) 