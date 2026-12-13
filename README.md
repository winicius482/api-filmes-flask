# 🎬 API de Filmes com Flask

API REST em Python para gerenciar um catálogo de filmes em SQLite, com **CRUD completo**, **histórico de edições** (auditoria) e **testes automatizados** com pytest.

## 📌 Funcionalidades

- Cadastro, consulta, edição e exclusão de filmes
- Registro automático de cada edição (título, diretor e ano, antes e depois) em uma tabela de histórico
- Carga inicial dos dados a partir de um arquivo CSV com Pandas
- 8 testes automatizados cobrindo todos os endpoints

## 🔗 Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/filmes` | Lista todos os filmes |
| GET | `/filmes/<id>` | Busca um filme pelo id |
| POST | `/filmes` | Cadastra um filme |
| PUT | `/filmes/<id>` | Edita um filme e registra a alteração no histórico |
| DELETE | `/filmes/<id>` | Exclui um filme |
| GET | `/filmes/<id>/historico` | Histórico de edições de um filme |
| GET | `/historico` | Histórico completo de edições |

## 📁 Estrutura

| Arquivo | Função |
|---|---|
| `api.py` | API Flask com os endpoints e a lógica de histórico |
| `carregar_csv.py` | Lê o `filmes.csv` com Pandas e cria o banco `filmes.db` |
| `test_api.py` | Testes automatizados com pytest |
| `filmes.csv` | Base de filmes |
| `filmes.db` | Banco SQLite |

## ▶️ Como rodar

```bash
git clone https://github.com/winicius482/api-filmes-flask.git
cd api-filmes-flask
pip install flask pandas pytest
python carregar_csv.py   # cria o banco a partir do CSV
python api.py            # sobe a API em http://localhost:5000
pytest                   # roda os testes
```

## 🛠️ Tecnologias

Python · Flask · SQLite · SQL · Pandas · pytest

## 👤 Autor

**Winicius César** · [LinkedIn](https://www.linkedin.com/in/winicius-cesar) · [Portfólio](https://portfoliowinicius.vercel.app)
