# Assistente de Auditoria Clínica com Inteligência Artificial

## Sobre o projeto

Este projeto explora o uso de Modelos de Linguagem de Grande Escala (LLMs) para automatizar a leitura e a extração de informações de prontuários médicos. 

Na área da saúde, grande parte dos dados valiosos está presa em textos não estruturados (como evoluções de enfermagem e laudos). O objetivo deste script é funcionar como um assistente de auditoria: o usuário faz uma pergunta em linguagem natural sobre os prontuários, e a IA busca a resposta estritamente no texto fornecido.

## Ética e Privacidade (LGPD)

Para garantir a segurança e o cumprimento das leis de proteção de dados (LGPD), este projeto utiliza **dados 100% sintéticos (fictícios)**. Nenhum dado real de paciente foi utilizado. A chave da API do Google Gemini é gerenciada via variável de ambiente e não é exposta no código.

## O que o script faz

1. Lê um arquivo de texto contendo as evoluções clínicas fictícias.
2. Inicia um chat interativo no terminal.
3. Envia a sua pergunta junto com o contexto dos prontuários para o modelo Gemini.
4. A IA processa o texto e devolve a resposta exata, sem inventar informações (técnica conhecida como *prompt grounding*).

## Tecnologias utilizadas

- Python 3
- Google GenAI (SDK oficial do Google para a API Gemini)
- Modelos de Linguagem (LLM)
