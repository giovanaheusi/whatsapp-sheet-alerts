# WhatsApp Sheet Alerts

> **EN:** A Python automation that reads an editorial calendar spreadsheet and sends WhatsApp alerts for every piece of content due for approval today.

Automação em Python que lê uma planilha de calendário editorial e envia um alerta no WhatsApp para cada conteúdo que precisa ir para aprovação no dia.

## 🎯 O problema

Em uma equipe de marketing, o calendário editorial vive numa planilha. Os prazos de envio para aprovação passavam despercebidos porque dependiam de alguém abrir o arquivo todos os dias e conferir linha por linha.

## ✅ A solução

Um script que roda sozinho todas as manhãs, confere a coluna **Data de envio p/ aprovação** e manda no WhatsApp o canal e o **Tema / Gancho** de cada conteúdo do dia. Ninguém precisa lembrar de abrir a planilha.

```
📌 Aprovação pendente hoje!

Canal: Instagram
Tema / Gancho: 3 mitos sobre hábitos saudáveis
```

## 🛠️ Tecnologias

- **Python 3.10+**
- **openpyxl** para ler o arquivo `.xlsx` direto do computador
- **requests** para chamar a API de envio
- **Green-API** para enviar mensagens pelo WhatsApp conectado por QR code
- **python-dotenv** para manter as credenciais fora do código
- **Agendador de Tarefas do Windows** para rodar todo dia no horário definido

## 🧭 Decisões do projeto

- **Começou com Google Sheets + Apps Script + CallMeBot**, mas o número do bot do CallMeBot parou de funcionar (é um problema recorrente do serviço). A troca para a Green-API usa o próprio WhatsApp do usuário, o que deixou o envio estável.
- **Leitura do arquivo local** em vez de migrar para o Google Sheets, para não mudar o fluxo de trabalho da equipe.
- **Credenciais em `.env`**, nunca no código, para o projeto poder ser compartilhado com segurança.

## ▶️ Como usar

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
2. Crie uma instância gratuita na [Green-API](https://green-api.com) e conecte seu WhatsApp pelo QR code.
3. Copie `.env.example` para `.env` e preencha com o ID da instância, o token e o número que vai receber os alertas.
4. Rode:
   ```bash
   python alerts.py
   ```
5. Para rodar todo dia, agende o comando no Agendador de Tarefas do Windows (ou no `cron`, em Linux e Mac).

O repositório inclui `exemplo_calendario.xlsx`, uma planilha com **dados fictícios** para testar.

### Estrutura esperada da planilha

| Linha | Conteúdo |
|---|---|
| 1 | Título |
| 2 | Cabeçalho: Semana, Canal, Formato, Tema / Gancho, Produzir até, Data de envio p/ aprovação, Responsável |
| 3 em diante | Um conteúdo por linha |

## ⚠️ Limitações e próximos passos

- O script roda somente se o computador estiver ligado no horário agendado. Um próximo passo é hospedar na nuvem (PythonAnywhere ou GitHub Actions).
- A Green-API não é a API oficial da Meta e é indicada para baixo volume. Para enviar a vários responsáveis em escala, o caminho é a API oficial do WhatsApp Business.
- Possíveis evoluções: avisar cada responsável no próprio número e enviar lembrete também na data de produção.

---

Feito por [Giovana Heusi](https://github.com/giovanaheusi)
