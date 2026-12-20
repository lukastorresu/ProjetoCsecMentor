# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Ajuda a identificar riscos, entender impactos e aplicar correções defensivas em ambientes autorizados | "Pode revisar esse código de laboratório em busca de vulnerabilidades?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 🛡️ Minha evolução: Análise de Vulnerabilidades

Neste projeto, evoluí o **DIO Agent** para atuar como um mentor de **segurança defensiva**. Em vez de responder direto com comandos ou soluções prontas, o agente agora confirma se o ambiente é próprio ou autorizado, coleta contexto aos poucos, avalia o risco com base em impacto, probabilidade e severidade e orienta a correção de forma didática.

### Por que escolhi essa especialização

Ao estudar cibersegurança, percebi que um chat genérico costuma despejar comandos sem saber se o servidor é de laboratório, qual é a exposição à rede ou qual é o meu nível de experiência. Especializando o agente, consigo praticar o raciocínio de análise de vulnerabilidades (entender o cenário → coletar contexto → avaliar risco → priorizar correções → prevenir) mantendo o foco ético e defensivo.

### Arquivos criados e alterados

**Criados:**

- [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) — roteiro passo a passo que o agente segue em análises defensivas de vulnerabilidades (com `name`, `description`, limites de uso, processo em 5 etapas e regras de segurança).
- [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) — resumo da skill voltado para leitura humana.
- [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) — base de conhecimento com os conceitos de **vulnerabilidade, ameaça e risco**, a **tríade CIA** (confidencialidade, integridade e disponibilidade), falhas comuns e boas práticas essenciais.
- [`agent/app.py`](agent/app.py) — script local de laboratório com login em SQLite, usado para testar a análise e validar a mitigação de SQL Injection com consulta parametrizada (`?`).
- [`docs/images/`](docs/images/) — pasta reservada para os prints dos testes.

**Alterados:**

- [`AGENTS.md`](AGENTS.md) — registro de `agent/knowledge/security-basics.md` na base de conhecimento e da skill `vulnerability-analysis` na tabela de skills.
- [`agent/persona.md`](agent/persona.md) — inclusão da seção **Em temas de segurança**, definindo a postura de mentor defensivo e o uso da skill.
- [`README.md`](README.md) — adição da skill na tabela principal e desta documentação da minha evolução.

### Melhoria que escolhi

Além do fluxo mínimo da skill, reforcei o projeto com três melhorias práticas:

1. **Base de conhecimento mais completa:** no [`security-basics.md`](agent/knowledge/security-basics.md), diferenciei explicitamente vulnerabilidade, ameaça e risco (com analogia simples) e expandi as boas práticas para incluir **autenticação forte/MFA**, **atualização contínua (patch management)** e **backups testados**.
2. **Roteiro defensivo rigoroso:** na skill [`vulnerability-analysis`](skills/vulnerability-analysis/SKILL.md), o agente pausa se a autorização não estiver clara, faz **uma pergunta de contexto por vez** antes de sugerir comandos e nunca promete que um sistema está "100% seguro".
3. **Validação em código local de laboratório:** em [`agent/app.py`](agent/app.py), apliquei consulta SQL parametrizada e corrigi o nome da coluna na query (`usename` → `username`) para manter o exemplo limpo e funcional em ambiente de estudo.

### Como rodar o agente no harness

1. Clone ou baixe este repositório:
   ```bash
   git clone https://github.com/lukastorresu/ProjetoCsecMentor.git
   cd ProjetoCsecMentor
   ```
2. Abra o terminal **dentro da pasta do projeto** (para que o harness leia `AGENTS.md`, `agent/persona.md`, `agent/knowledge/` e `skills/`).
3. Inicie o harness de sua preferência — por exemplo, **Hermes** (`hermes`) ou **Google Antigravity** (abrindo a pasta do projeto no app/IDE).
4. Converse naturalmente com o agente. Exemplos para testar a especialização:
   - *"Revise o arquivo `agent/app.py` e me diga se o SQL Injection foi mitigado e o que ainda pode melhorar."*
   - *"Tenho um servidor Ubuntu de laboratório exposto na internet, como começo a proteger?"*

### Evidências (prints)

Os prints dos testes estão salvos em [`docs/images/`](docs/images/):

#### Análise no Hermes (`agent/app.py`)

![Análise do código no Hermes](docs/images/Print%201%20Analise%20Hermes.png)

#### Perguntas de contexto em cenário de laboratório

![Perguntas de contexto do agente](docs/images/Print%202%20Perguntas%20de%20Contexto.png)

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── app.py               Código local de laboratório para testes (login SQLite parametrizado)
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           Base de conhecimento (DIO e fundamentos de segurança)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    └── images/              Prints e evidências dos testes
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
