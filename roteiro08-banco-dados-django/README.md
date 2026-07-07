# Roteiro 08 — Banco de Dados e ORM (Django + MySQL)

Projeto completo do Roteiro Prático 08 (TAI 2026 — IFSC Campus Garopaba), evoluindo o
domínio de controle de alunos do Roteiro 07 para persistência com MySQL via Django ORM.

## Pré-requisitos

- Python 3.10+
- XAMPP com MySQL ativo (porta 3306), usuário `root` sem senha
- pip

## 1. Instalar dependências

Sem uso de ambiente virtual (conforme roteiro do laboratório):

```bash
pip install django pymysql
# ou
pip install --user django pymysql
```

## 2. Subir o MySQL (XAMPP)

1. Abra o XAMPP Control Panel.
2. Clique em **Start** no módulo **MySQL** (e também **Apache** se quiser usar o phpMyAdmin).
3. Confirme que o MySQL está com status **Running** na porta 3306.

## 3. Criar o banco de dados

1. Acesse `http://127.0.0.1/phpmyadmin/`.
2. Aba **Bancos de dados** → nome `tai_roteiro08` → conjunto de caracteres
   `utf8mb4_general_ci` → **Criar**.

## 4. Rodar as migrações e popular dados

```bash
python manage.py migrate
python manage.py popular_dados
```

## 5. Criar superusuário (opcional, para o admin)

```bash
python manage.py createsuperuser
```

## 6. Executar o servidor

```bash
python manage.py runserver
```

Acesse `http://127.0.0.1:8000/` para o frontend e `http://127.0.0.1:8000/admin/` para o
Django Admin.

## Estrutura do projeto

```
roteiro08-banco-dados-django/
├── manage.py
├── requirements.txt
├── config/
│   ├── __init__.py       (pymysql.install_as_MySQLdb())
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── alunos/
│   ├── __init__.py
│   ├── apps.py
│   ├── models.py         (Aluno, Nota — ForeignKey)
│   ├── views.py          (API com ORM: GET/POST/PATCH/DELETE)
│   ├── urls.py
│   ├── admin.py          (AlunoAdmin + NotaInline)
│   ├── migrations/
│   │   ├── __init__.py
│   │   ├── 0001_initial.py           (cria Aluno e Nota)
│   │   └── 0002_aluno_matricula.py   (adiciona campo matricula)
│   └── management/
│       ├── __init__.py
│       └── commands/
│           ├── __init__.py
│           └── popular_dados.py
├── templates/
│   └── index.html        (cards, badges, edição, notas — Fetch API)
└── static/
    └── style.css
```

## Rotas da API

| Rota                          | Método | Efeito                                  |
|--------------------------------|--------|------------------------------------------|
| `/`                            | GET    | Página `index.html`                      |
| `/api/alunos`                  | GET    | Lista alunos + notas (ORM)                |
| `/api/alunos`                  | POST   | Insere aluno                              |
| `/api/alunos/<id>`             | PATCH  | Atualiza nome, idade, matrícula           |
| `/api/alunos/<id>`             | DELETE | Remove aluno e notas (CASCADE)            |
| `/api/alunos/<id>/notas`       | POST   | Insere nota ligada ao aluno                |
| `/api/notas/<id>`              | DELETE | Remove nota                               |

## Checklist de critérios de entrega

- [x] MySQL configurado; tabelas criadas via migrações (`0001_initial`, `0002_aluno_matricula`)
- [x] Relação Aluno ↔ Nota (ForeignKey, `on_delete=CASCADE`, `related_name="notas"`)
- [x] GET lista alunos com notas (`prefetch_related`)
- [x] POST cadastra aluno
- [x] PATCH edita aluno
- [x] POST em `/notas` adiciona nota
- [x] DELETE remove nota ou aluno
- [x] Frontend com cards, badges (aprovado/reprovado/sem notas), edição e formulário de
      nota sem recarregar a página
- [x] Campo `matricula` incluído após migração de alteração de schema
