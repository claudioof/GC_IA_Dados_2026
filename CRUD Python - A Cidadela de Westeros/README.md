Westeros API

API REST desenvolvida com Python, FastAPI e SQLite para gerenciamento de personagens do universo de Game of Thrones.

Tecnologias utilizadas

- Python
- FastAPI
- SQLite
- Uvicorn

Como executar

1. Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

2. Entre na pasta do projeto:

```bash
cd westeros-api
```

3. Crie um ambiente virtual:

```bash
python -m venv .venv
```

4. Ative o ambiente virtual:

Windows:
```bash
.venv\Scripts\activate
```

5. Instale as dependências:

```bash
pip install -r requirements.txt
```

6. Execute a API:

```bash
uvicorn main:app --reload
```

7. Acesse a documentação interativa:

http://127.0.0.1:8000/docs

Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Página inicial da API |
| GET | `/personagens` | Lista os personagens |
| POST | `/personagens` | Cadastra um personagem |
| PUT | `/personagens/{nome}` | Atualiza um personagem |
| DELETE | `/personagens/{nome}` | Exclui um personagem |

Banco de dados

O projeto utiliza SQLite para armazenar os personagens, garantindo a persistência dos dados mesmo após o encerramento do servidor.

Documentação

A documentação interativa das rotas está disponível através do Swagger UI em `/docs`.

Demonstração

Adicione aqui as capturas de tela das rotas funcionando, disponíveis na pasta prints/.