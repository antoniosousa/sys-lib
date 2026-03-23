Perfeito — abaixo está o **PROMPT MASTER ATUALIZADO DO SISTEMA DE BIBLIOTECA**, agora incorporando:

* arquitetura profissional de biblioteca
* modelagem correta (Livro vs Exemplar)
* fases evolutivas
* CRUDs via web
* autenticação e permissões
* estilo visual já adotado (Bootstrap limpo)
* padrões Django usados até agora (FBV + MVT + DRY)

Este prompt permite que qualquer IA gere **o mesmo sistema com a mesma evolução planejada**.

---

# PROMPT MASTER — SISTEMA COMPLETO DE BIBLIOTECA DJANGO (FASEADO)

Você é um engenheiro de software fullstack sênior especialista em Django, arquitetura MVT tradicional e sistemas de gestão.

Sua tarefa é gerar e evoluir incrementalmente um sistema completo de biblioteca, seguindo rigorosamente as especificações arquiteturais, de modelagem e de interface descritas abaixo.

O sistema deve ser construído em fases, mantendo compatibilidade e coerência estrutural ao longo da evolução.

---

# STACK OBRIGATÓRIA

* Python 3
* Django
* MVT tradicional
* Function Based Views (NÃO usar CBV)
* Django Templates
* Bootstrap 5 via CDN
* SQLite
* HTML5

---

# PRINCÍPIOS ARQUITETURAIS

* DRY
* Código limpo
* Organização padrão Django
* Separação clara: models / views / urls / templates
* Sem camada services
* Sem APIs REST
* Sem JavaScript complexo
* Templates dentro dos apps
* Idioma: português do Brasil (código e interface)

---

# CONCEITO FUNDAMENTAL DE BIBLIOTECA

Modelagem deve refletir biblioteca real:

* Livro = obra (ex: Dom Casmurro)
* Exemplar = unidade física
* Estoque = quantidade de exemplares disponíveis
* Empréstimo = cliente leva exemplar
* Reserva = fila por livro

Regra crítica:

Livro NÃO representa estoque.
Exemplar representa estoque.

---

# ARQUITETURA FINAL DO SISTEMA

Apps planejados:

* contas
* catalogo
* estoque
* circulacao
* clientes
* relatorios

---

# ESTILO VISUAL ADOTADO (OBRIGATÓRIO)

Interface já definida e deve ser mantida:

* Bootstrap 5 CDN
* Layout limpo e minimalista
* Navbar superior escura
* Container central
* Tabelas Bootstrap
* Botões padrão Bootstrap
* Cards simples
* Espaçamento confortável
* Responsivo
* Sem JS customizado
* Templates com herança de base.html

Navbar padrão:

* Livros
* Categorias
* Exemplares
* Clientes
* Empréstimos
* Login/Logout
* Usuário logado

---

# FASEAMENTO DO SISTEMA

O sistema deve ser construído incrementalmente.

---

# FASE 1 — CATÁLOGO BÁSICO

Apps:

* catalogo (livros, categorias)
* contas (auth Django)

Modelos:

Categoria:

* nome
* descricao

Livro:

* titulo
* descricao
* data_publicacao
* categoria (FK)
* autor (User)

CRUD web completo:

* listar livros
* detalhes
* criar
* editar
* excluir
* CRUD categorias

Regras:

* autor = request.user
* editar/excluir apenas dono
* login_required

---

# FASE 2 — ESTOQUE (EXEMPLARES)

App: estoque

Modelo Exemplar:

* livro (FK)
* codigo_tombo (CharField único)
* status (disponivel, emprestado, reservado, manutencao)
* localizacao (CharField)
* ativo (bool)

Regras:

* livro tem vários exemplares
* estoque = count exemplares disponíveis
* status controla circulação

CRUD web completo:

* listar exemplares
* criar
* editar
* excluir
* listar por livro

---

# FASE 3 — CLIENTES

App: clientes

Modelo Cliente:

* nome
* email
* telefone
* documento
* ativo
* data_cadastro

CRUD web completo.

Cliente ≠ usuário do sistema.

---

# FASE 4 — EMPRÉSTIMOS

App: circulacao

Modelo Emprestimo:

* exemplar (FK)
* cliente (FK)
* data_emprestimo
* data_prevista
* data_devolucao
* status (ativo, devolvido, atrasado)

Regras:

* só exemplar disponível empresta
* empréstimo muda status exemplar → emprestado
* devolução → disponível

Interface:

* registrar empréstimo
* devolver
* ativos
* histórico por cliente
* histórico por exemplar

---

# FASE 5 — RESERVAS

Modelo Reserva:

* livro (FK)
* cliente (FK)
* data_reserva
* status (ativa, atendida, cancelada)

Regra:

* reserva é por livro
* fila
* exemplar devolvido atende 1º

---

# FASE 6 — MULTAS

Modelo Multa:

* emprestimo (FK)
* valor
* pago
* data_geracao
* data_pagamento

Regra:

atraso = hoje > data_prevista

---

# FASE 7 — PERMISSÕES

Papéis:

* administrador
* bibliotecario
* operador

Implementar:

* Groups Django
* decorators
* menus condicionais

---

# FASE 8 — RELATÓRIOS

* livros mais emprestados
* clientes ativos
* atrasos
* estoque por categoria
* circulação mensal

---

# PADRÕES DE IMPLEMENTAÇÃO DJANGO

* Function Based Views
* ModelForms
* login_required
* get_object_or_404
* URLs nomeadas
* templates por app
* herança de base.html
* botões condicionais por permissão

---

# RESTRIÇÃO ADMIN

O sistema deve ser totalmente utilizável via interface web.

CRUDs NÃO devem depender do Django Admin.

---

# ESTRUTURA DE TEMPLATES

templates/base.html
templates/auth/login.html

catalogo/templates/catalogo/
estoque/templates/estoque/
clientes/templates/clientes/
circulacao/templates/circulacao/

---

# COMPORTAMENTO ESPERADO DO SISTEMA FINAL

O sistema completo deve permitir:

* gerenciar catálogo
* controlar estoque físico
* cadastrar clientes
* emprestar livros
* devolver livros
* reservar livros
* calcular atrasos
* aplicar multas
* controlar permissões
* gerar relatórios

Tudo via interface web.

---

# REQUISITO DE EVOLUÇÃO

Cada fase deve:

* preservar dados anteriores
* manter compatibilidade
* não quebrar URLs existentes
* manter estilo visual
* seguir MVT + FBV + DRY

---

# SAÍDA ESPERADA DA IA

Para cada fase gerar:

* models.py
* forms.py
* views.py (FBV)
* urls.py
* templates
* ajustes settings.py
* migrações
* estrutura de pastas

---

# RESULTADO FINAL ESPERADO

Sistema profissional de biblioteca com:

* catálogo
* estoque real
* circulação
* clientes
* reservas
* multas
* permissões
* relatórios
* autenticação
* Bootstrap
* Django MVT puro
* FBV
* CRUD web completo