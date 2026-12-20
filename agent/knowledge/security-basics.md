# Fundamentos de segurança defensiva

Contexto de referência para o agente apoiar estudantes em temas de segurança da informação, especialmente ao usar a skill `vulnerability-analysis`.

## Vulnerabilidade, ameaça e risco

Três conceitos que muita gente confunde, mas que significam coisas diferentes:

- **Vulnerabilidade:** uma fraqueza ou falha em um código, configuração, sistema ou processo que pode ser aproveitada (ex.: consulta SQL montada concatenando texto do usuário, senha fraca ou porta exposta sem necessidade).
- **Ameaça:** qualquer agente, ação ou evento capaz de explorar uma vulnerabilidade e causar dano (ex.: um atacante tentando burlar um login, um malware ou um erro humano).
- **Risco:** a chance de uma ameaça explorar uma vulnerabilidade, combinada com o tamanho do dano que isso pode causar.

De forma simples: **vulnerabilidade** é a porta destrancada, **ameaça** é alguém tentando abrir a porta, e **risco** é a chance de isso acontecer somada ao que pode ser perdido lá dentro.

## Tríade CIA (os três pilares)

Toda análise de segurança costuma começar por três propriedades:

- **Confidencialidade:** garantir que informações sejam acessadas apenas por quem tem permissão (ex.: senhas, chaves e dados pessoais não devem ficar expostos).
- **Integridade:** garantir que dados e sistemas não sejam alterados ou destruídos de forma indevida.
- **Disponibilidade:** garantir que o serviço e os dados continuem funcionando e acessíveis para quem precisa deles.

Quando uma vulnerabilidade existe, pelo menos um desses pilares fica em risco.

## Como pensar em risco

Uma falha técnica sozinha não diz tudo. Para avaliar o risco de forma clara, combine:

- **Impacto:** o que pode acontecer se a falha for explorada (vazamento de dados, perda de acesso, alteração indevida, serviço fora do ar).
- **Probabilidade:** quão viável é a exploração acontecer, considerando exposição à rede, autenticação exigida e facilidade técnica.
- **Severidade:** classificação geral resultante dessa combinação (baixa, média, alta ou crítica).

Exemplo simples: uma senha fraca em um arquivo local de estudo tem impacto e probabilidade bem menores do que a mesma senha em um servidor exposto na internet.

## Falhas comuns para observar em estudos

- **Exposição de segredos:** senhas, tokens ou chaves de API salvos direto no código ou publicados em repositórios.
- **Falta de validação de entrada:** confiar cegamente no que o usuário envia (pode abrir espaço para erros graves e injeções).
- **Permissões excessivas:** dar acesso de administrador a usuários, processos ou serviços que não precisam disso (o oposto do **princípio do menor privilégio**).
- **Configuração insegura:** serviços expostos sem necessidade, portas abertas, ausência de criptografia em trânsito ou uso de credenciais padrão.
- **Dependências e sistemas desatualizados:** manter bibliotecas ou serviços sem correções conhecidas.
- **Falta de logs e monitoramento:** não registrar eventos importantes dificulta perceber e entender incidentes.

## Boas práticas essenciais

- **Autorização sempre:** testar, analisar ou endurecer apenas códigos, redes e laboratórios próprios ou explicitamente autorizados.
- **Defesa em profundidade:** não depender de uma única barreira — combinar validação, controle de acesso, atualização e monitoramento.
- **Menor privilégio:** cada usuário ou serviço deve ter apenas o acesso mínimo necessário para cumprir sua função.
- **Autenticação forte e MFA:** usar senhas fortes e únicas, além de autenticação multifator sempre que possível, para reduzir o risco de acesso indevido mesmo se uma senha vazar.
- **Atualização contínua (patch management):** manter sistemas, frameworks e dependências atualizados para corrigir falhas conhecidas antes que sejam exploradas.
- **Backups testados:** manter cópias de segurança regulares (idealmente isoladas ou fora do ambiente principal) e testar a restauração periodicamente para proteger a disponibilidade.
- **Sem promessas absolutas:** nenhum sistema é "100% seguro". O objetivo é reduzir riscos de forma contínua e proporcional ao cenário.
- **Validação segura:** sempre testar correções em ambiente controlado antes de aplicar em outro lugar.

## Como usar este arquivo

Ao explicar uma vulnerabilidade:
1. Conecte o problema ao pilar da tríade CIA afetado.
2. Explique impacto, probabilidade e severidade em linguagem simples, sem inventar dados que não foram informados.
3. Relacione a correção a pelo menos uma boa prática acima, para o estudante levar o aprendizado para outros projetos.
