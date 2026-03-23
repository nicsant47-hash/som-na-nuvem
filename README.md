# 🎵 Som na Nuvem – Chatbot de Suporte

Chatbot desenvolvido com **Rasa Open Source** para suporte aos assinantes da plataforma de streaming de música **Som na Nuvem**.

---

## 📁 Estrutura do Projeto

```
som_na_nuvem/
├── actions/
│   └── actions.py        # Custom action: action_fornecer_suporte
├── data/
│   ├── nlu.yml           # Intenções e entidades de treinamento
│   ├── stories.yml       # Histórias de conversa
│   └── rules.yml         # Regras fixas
├── config.yml            # Pipeline NLU e políticas
├── domain.yml            # Intents, slots, entities, responses, actions
├── endpoints.yml         # Configuração do servidor de actions
├── credentials.yml       # Canais de comunicação
└── README.md
```

---

## ⚙️ Como executar

### 1. Ativar o ambiente
```bash
conda activate chatbot
```

### 2. Treinar o modelo
```bash
rasa train
```

### 3. Terminal 1 – Servidor de actions
```bash
rasa run actions
```

### 4. Terminal 2 – Iniciar o chat
```bash
rasa shell --endpoints endpoints.yml
```

---

## 💬 Exemplos de uso

| Mensagem do usuário | Resposta esperada |
|---|---|
| `oi` | Saudação de boas-vindas |
| `não consigo acessar minha conta` | Passo a passo para recuperar acesso |
| `quero mudar meu plano` | Lista de planos disponíveis |
| `o aplicativo não funciona` | Instruções de troubleshooting |
| `problema com pagamento` | Encaminhamento para atendente humano |
| `quero falar com um atendente` | Encaminhamento imediato |
| `tchau` | Despedida |

---

## 🧩 Componentes principais

- **Entity:** `problema` – captura o tipo de problema relatado
- **Slot:** `problema` – armazena o problema identificado durante a conversa
- **Action:** `action_fornecer_suporte` – consulta a base de dados e retorna a solução ou encaminha para atendente humano

---

## 🗄️ Base de dados (embutida no actions.py)

| Problema | Solução automática | Encaminha atendente |
|---|---|---|
| acesso / login / senha | ✅ | ❌ |
| plano / upgrade / cancelamento | ✅ | ❌ |
| aplicativo / app | ✅ | ❌ |
| download / offline / playlist / música | ✅ | ❌ |
| pagamento / cobrança | ✅ | ✅ |
| problema desconhecido | mensagem padrão | ✅ |
