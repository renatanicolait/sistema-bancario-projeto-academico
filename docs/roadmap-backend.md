# Plano de evolução Backend — Sistema Bancário

## Objetivo

Transformar o projeto acadêmico de Sistema Bancário em Python em um projeto de portfólio Backend, evoluindo por etapas e preservando o que já foi desenvolvido. A proposta é consolidar primeiro a lógica de programação e orientação a objetos; depois introduzir persistência, arquitetura web, API REST, segurança, testes e implantação.

**Princípio de trabalho:** não reescrever tudo de uma vez. Cada etapa deve partir de uma versão funcional, acrescentar uma capacidade concreta e manter o histórico de evolução no GitHub.

## 1. Ponto de partida: projeto atual

O projeto existente é um sistema bancário acadêmico em Python, baseado em Programação Orientada a Objetos (POO). O escopo documentado inclui cadastro de clientes, gerenciamento de contas, depósitos, saques, transferências, consulta de saldo e extrato.

Estrutura atualmente descrita no README:

```text
sistema-bancario/
├── operacoes/
├── utilitarios/
├── cliente.py
├── conta.py
├── main.py
├── README.md
└── .gitignore
```

Tecnologias atualmente declaradas: Python 3.14, POO, Git e GitHub. O projeto ainda não declara framework web, API REST ou banco de dados. Essas tecnologias entram como possibilidades das próximas etapas, não como algo que já faça parte do projeto.

## 2. Visão geral da evolução

| Etapa | Foco | Resultado esperado |
|---|---|---|
| 0 | Concluir versão atual | Sistema Python/POO funcional e regras de negócio organizadas. |
| 1 | Qualidade do código | Código modular, validações consistentes e tratamento de erros. |
| 2 | Testes automatizados | Testes das regras de negócio e prevenção de regressões. |
| 3 | Modelagem e PostgreSQL | Dados persistidos em banco relacional. |
| 4 | Integração Python + banco | Aplicação acessa o banco por uma camada de persistência. |
| 5 | Django e aplicação web | Sistema acessível pelo navegador. |
| 6 | API REST com DRF | Operações disponíveis por endpoints HTTP e JSON. |
| 7 | Autenticação e autorização | Usuários autenticados e acesso controlado. |
| 8 | Transações e segurança | Operações consistentes e proteção de dados. |
| 9 | Docker, documentação e implantação | Projeto reproduzível, publicado e apresentável. |

## 3. Etapa 0 — concluir a versão original

Antes de introduzir frameworks ou banco de dados, a versão atual precisa estar compreensível, executável e coerente com o objetivo acadêmico.

Revisar:
- Cadastro de clientes e criação/associação de contas.
- Depósito: aceitar somente valores válidos e positivos.
- Saque: verificar saldo, limites e regras previstas no projeto.
- Transferência: validar origem, destino e valor; impedir operações inválidas.
- Saldo e extrato: apresentar informações de forma consistente.
- Separar dados, regras de negócio, operações e interface de terminal.
- Tratar erros sem encerrar o programa inesperadamente.

**Critério de conclusão:** todas as funcionalidades previstas no escopo original devem funcionar, e os casos inválidos mais importantes devem ser tratados. O README deve explicar como configurar o ambiente e executar o sistema.

**Entrega:** versão estável em Python/POO, identificada por um commit ou tag no GitHub.

## 4. Etapa 1 — qualidade e organização do código

Depois de concluir o comportamento, melhorar a estrutura sem mudar desnecessariamente as funcionalidades.

- Definir responsabilidades claras para Cliente, Conta e operações.
- Evitar duplicação das regras de depósito, saque e transferência.
- Usar nomes claros e consistentes.
- Separar regras de negócio da entrada e saída pelo terminal.
- Criar exceções próprias quando isso tornar os erros mais claros.
- Adicionar documentação curta às classes e métodos públicos.
- Adotar formatação consistente e ferramentas de qualidade, quando fizer sentido.

Exemplo conceitual: a regra que verifica se um saque é permitido deve ficar na lógica da conta ou em um serviço de domínio, e não misturada com comandos `input()` e `print()`.

**Entrega:** estrutura legível, responsabilidades definidas e regras de negócio menos dependentes da interface.

## 5. Etapa 2 — testes automatizados

Testes automatizados verificam se o sistema continua se comportando como esperado quando o código é alterado. Em Python, pode-se começar com `unittest` (biblioteca padrão) ou `pytest`.

Cobrir:
- Criação de cliente e conta.
- Depósito válido e rejeição de valor zero ou negativo.
- Saque dentro do saldo e tentativa acima do saldo.
- Transferência válida e tentativas com contas ou valores inválidos.
- Atualização do saldo após cada operação.
- Conteúdo e ordenação do extrato conforme as regras definidas.

Começar testando as regras de negócio sem interface web. Isso ajuda a identificar se o problema está na regra ou na camada que apresenta os dados.

**Entrega:** testes executáveis por um comando documentado no README.

## 6. Etapa 3 — modelagem de dados e PostgreSQL

Quando a versão em memória estiver estável, o próximo passo é fazer os dados sobreviverem ao encerramento do programa. Para isso, introduzir um banco relacional, preferencialmente PostgreSQL.

### Modelagem inicial sugerida

| Tabela | Finalidade | Exemplos de campos |
|---|---|---|
| `clientes` | Dados dos clientes | `id`, `nome`, `email`, `documento`, `criado_em` |
| `contas` | Contas bancárias | `id`, `cliente_id`, `numero`, `tipo`, `saldo`, `ativa` |
| `transacoes` | Movimentações | `id`, `conta_origem_id`, `conta_destino_id`, `tipo`, `valor`, `data_hora`, `descricao` |

Esta é uma proposta inicial, não a descrição de um banco já existente. As decisões finais dependem das regras do projeto. Uma transferência pode ser registrada como uma transação com origem e destino ou como lançamentos relacionados para cada conta.

### Conceitos SQL a aplicar

- `PRIMARY KEY` e `FOREIGN KEY`.
- Restrições `NOT NULL`, `UNIQUE` e `CHECK` quando adequadas.
- Tipos apropriados para valores monetários; evitar `float` para dinheiro.
- `SELECT`, `INSERT`, `UPDATE` e `DELETE`.
- `JOIN` para consultar dados relacionados.
- Índices quando houver necessidade de melhorar consultas.

**Entrega:** diagrama do banco, script de criação das tabelas e consultas SQL documentadas.

## 7. Etapa 4 — conectar Python ao banco

A aplicação passa a ler e gravar no PostgreSQL. É importante evitar espalhar comandos SQL por todas as classes. Uma camada de repositório (*repository*) pode concentrar a persistência, mantendo as regras bancárias separadas do acesso ao banco.

Uma estrutura possível, a ser adotada gradualmente:

```text
sistema-bancario/
├── app/
│   ├── domain/          # entidades e regras de negócio
│   ├── repositories/    # leitura e gravação no banco
│   ├── services/        # casos de uso
│   └── ...
├── tests/
├── README.md
└── .env.example
```

Cuidados:
- Manter credenciais fora do código e do GitHub.
- Usar variáveis de ambiente para configurações sensíveis.
- Tratar falhas de conexão e erros de integridade.
- Usar consultas parametrizadas ou ferramenta que proteja contra SQL injection.
- Definir como a aplicação inicia e encerra conexões.

**Entrega:** clientes, contas e transações permanecem disponíveis depois de fechar e abrir novamente a aplicação.

## 8. Etapa 5 — Django e aplicação web

Com a lógica e a persistência compreendidas, Django pode ser introduzido para construir uma aplicação web. O framework oferece estrutura para URLs, Views, Templates, Models, autenticação e acesso ao banco por ORM.

- Criar um projeto Django e uma aplicação para o domínio bancário.
- Representar clientes, contas e transações por Models.
- Criar e aplicar migrations.
- Criar Views para receber requisições e executar casos de uso.
- Criar Templates HTML para cadastro, consulta e movimentação.
- Configurar URLs para ligar caminhos às Views.
- Usar formulários e validações para receber dados.

Nesta fase, o sistema pode ser utilizado por páginas HTML. A API REST fica para a etapa seguinte. Será necessário decidir como reaproveitar as classes e regras da versão original: preservar a lógica útil, sem copiar mecanicamente toda a estrutura antiga para dentro do Django.

**Entrega:** aplicação web que permite executar os principais fluxos pelo navegador.

## 9. Etapa 6 — API REST com Django REST Framework

Uma API REST permite que outros programas se comuniquem com o backend por HTTP. Em vez de devolver páginas HTML, a API normalmente recebe e retorna dados em JSON. Django REST Framework (DRF) é uma extensão utilizada para construir APIs sobre Django.

### Endpoints iniciais ilustrativos

| Método | Endpoint | Objetivo |
|---|---|---|
| GET | `/api/clientes/` | Listar clientes. |
| POST | `/api/clientes/` | Cadastrar cliente. |
| GET | `/api/clientes/{id}/` | Consultar cliente. |
| GET | `/api/contas/{id}/` | Consultar conta permitida. |
| POST | `/api/contas/{id}/depositos/` | Registrar depósito. |
| POST | `/api/contas/{id}/saques/` | Solicitar saque. |
| POST | `/api/transferencias/` | Solicitar transferência. |
| GET | `/api/contas/{id}/transacoes/` | Consultar movimentações. |

Os caminhos são exemplos de desenho da API e podem ser ajustados. Para operações financeiras, prefira endpoints que representem ações de negócio claramente, em vez de permitir que o cliente altere diretamente o saldo.

### Conceitos de API

- Métodos HTTP: GET, POST, PUT, PATCH e DELETE.
- Status codes: 200, 201, 204, 400, 401, 403, 404 e 500.
- JSON para representar dados enviados e recebidos.
- Serializers para validar e transformar dados.
- Views, ViewSets e routers do DRF.
- Paginação, filtros e ordenação.
- Documentação de endpoints, parâmetros, respostas e erros.

**Entrega:** API documentada e testável por ferramenta como Postman ou Insomnia.

## 10. Etapa 7 — autenticação, autorização e proteção de dados

Um sistema bancário lida com operações sensíveis. Mesmo sendo didático, o projeto deve demonstrar que acesso e autorização foram considerados.

- Diferenciar autenticação (quem é o usuário) de autorização (o que pode fazer).
- Exigir autenticação para consultar contas e movimentações privadas.
- Garantir que cada usuário acesse somente contas autorizadas.
- Nunca armazenar senhas em texto puro; utilizar hash seguro.
- Não retornar dados pessoais desnecessários na API.
- Guardar segredos em variáveis de ambiente e não publicar arquivos `.env`.
- Validar entradas e impor limites adequados às operações.

Usar somente dados fictícios. O projeto não deve ser apresentado como sistema bancário apto para produção.

## 11. Etapa 8 — transações, concorrência e consistência

Uma transferência precisa preservar a consistência. Não pode debitar uma conta e falhar antes de creditar a outra, deixando o sistema em estado incorreto.

- Agrupar operações relacionadas em uma transação de banco, confirmando ou desfazendo o conjunto.
- Definir regras para impedir saldo negativo quando não permitido.
- Considerar requisições simultâneas sobre a mesma conta.
- Estudar bloqueios e controle de concorrência quando necessário.
- Registrar movimentações de forma auditável.
- Tratar repetição de requisições para reduzir o risco de duplicar operações.

No Django, transações atômicas podem ser implementadas com `transaction.atomic()`. O controle de concorrência e a idempotência devem ser aplicados conforme o desenho escolhido.

**Entrega:** transferência consistente, com testes de sucesso e falha.

## 12. Etapa 9 — qualidade profissional: testes, logs e documentação

### Testes
- Testes unitários para regras de negócio.
- Testes de integração com o banco.
- Testes de API para status HTTP, validação e permissões.
- Testes de erros e limites.
- Dados de teste isolados, sem informações pessoais reais.

### Logs e erros
- Registrar eventos técnicos relevantes sem expor senhas, tokens ou dados sensíveis.
- Retornar mensagens compreensíveis ao consumidor da API.
- Manter detalhes técnicos nos logs sem vazar informações.
- Evitar capturar exceções genéricas e ignorar o problema silenciosamente.

### Documentação
- README com objetivo, funcionalidades, tecnologias e execução.
- Diagrama de entidades e relacionamentos (ER).
- Descrição da arquitetura e das responsabilidades das camadas.
- Documentação dos endpoints e exemplos de requisição/resposta.
- Instruções para configurar ambiente e executar testes.
- Limitações conhecidas e melhorias futuras.

## 13. Etapa 10 — Docker e implantação

Docker ajuda a empacotar a aplicação e suas dependências para tornar o ambiente reproduzível. A implantação coloca a aplicação em um ambiente acessível.

- Criar um Dockerfile para a aplicação.
- Usar Docker Compose para executar aplicação e PostgreSQL em conjunto no desenvolvimento.
- Configurar variáveis de ambiente sem incluir segredos.
- Executar migrations no processo adequado de implantação.
- Configurar logs e tratamento de falhas.
- Publicar em plataforma compatível com Python/Django e PostgreSQL.
- Documentar a URL da aplicação e da API, quando disponíveis.

**Entrega:** outra pessoa consegue clonar o repositório, seguir o README e executar o projeto sem depender das configurações locais da desenvolvedora.

## 14. Tecnologias: quando entram e por quê

| Tecnologia | Momento sugerido | Papel |
|---|---|---|
| Python e POO | Desde o início | Entidades, regras e operações. |
| Git e GitHub | Desde o início | Versionamento e histórico. |
| unittest ou pytest | Após estabilizar regras | Testes automatizados. |
| SQL e PostgreSQL | Após versão em memória | Persistência e modelagem relacional. |
| Django | Após compreender persistência | Aplicação web. |
| Django ORM | Com Models Django | Mapeamento objeto-relacional. |
| Django REST Framework | Depois da aplicação web básica | API REST. |
| Docker | Com aplicação e banco estáveis | Ambiente reproduzível. |
| CI | Quando houver testes | Executar verificações automaticamente. |

## 15. Organização do GitHub durante a evolução

- Manter a branch `main` estável.
- Criar branches para mudanças maiores, como `feature/testes-unitarios` ou `feature/persistencia-postgresql`.
- Fazer commits pequenos e claros: "Adiciona testes para saque".
- Atualizar o README ao concluir cada marco.
- Criar tags ou releases para identificar versões importantes.
- Não enviar `.venv`, `.env`, senhas, tokens ou dados pessoais para o GitHub.

## 16. Critérios de conclusão do portfólio

- README completo e atualizado.
- Código organizado em módulos com responsabilidades claras.
- Regras de negócio preservadas e testadas.
- PostgreSQL com esquema documentado e migrations.
- API REST com endpoints coerentes e documentação.
- Autenticação e autorização demonstráveis.
- Tratamento consistente de erros e operações atômicas.
- Testes automatizados executáveis.
- Docker ou instruções reproduzíveis de ambiente.
- Demonstração com dados fictícios e limitações declaradas.

## 17. Ordem recomendada de execução

1. Revisar o código atual e concluir as funcionalidades do escopo acadêmico.
2. Melhorar a organização e separar regras de negócio da interface de terminal.
3. Criar testes automatizados para as operações bancárias.
4. Desenhar o modelo relacional e praticar SQL no PostgreSQL.
5. Conectar a aplicação Python ao banco, preservando as regras de negócio.
6. Estudar Django e transformar o sistema em aplicação web.
7. Adicionar Django REST Framework e construir a API.
8. Implementar autenticação, autorização e proteção de dados.
9. Garantir consistência das operações com transações e testes.
10. Adicionar Docker, documentação final e implantação.

## 18. O que não fazer agora

- Não começar reescrevendo o projeto inteiro em Django.
- Não adicionar DRF antes de compreender o fluxo básico do Django.
- Não misturar banco, API, autenticação e Docker enquanto as regras originais estiverem instáveis.
- Não presumir que o projeto atual já utiliza PostgreSQL, Django ou API REST: são etapas futuras.
- Não usar dados bancários reais nem apresentar o projeto como sistema financeiro de produção.

## 19. Resultado esperado para o portfólio

Ao final, o repositório poderá demonstrar uma trajetória técnica completa: fundamentos de Python e POO; organização de código e testes; modelagem relacional e SQL; persistência com PostgreSQL; desenvolvimento web com Django; API REST com DRF; autenticação e autorização; consistência transacional; conteinerização e documentação.

Essa evolução permite explicar em entrevistas não apenas quais ferramentas foram utilizadas, mas por que cada tecnologia foi introduzida, quais problemas resolveu e como as decisões de arquitetura foram tomadas.

Este documento é um roteiro de estudo e desenvolvimento. A ordem e as tecnologias podem ser ajustadas conforme o andamento do projeto. O foco é construir uma base sólida, etapa por etapa.
