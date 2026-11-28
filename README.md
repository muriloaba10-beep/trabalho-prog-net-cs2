# Melhores times de Counter-Strike

Projeto acadêmico em Django sobre times de destaque, jogadores e conquistas de 2013 a 2025. A seleção usa fontes e critérios indicados em cada registro; 2013 a 2022 são CS:GO e 2023 inclui a transição para CS2. Os jogadores indicados são exemplos de destaque e não necessariamente a escalação completa. Os dados são editáveis e não atualizados automaticamente. O ano de 2026 ainda está em andamento e não tem time do ano definido.

## Como rodar

Requer Python 3.10 ou superior. No Windows, na pasta do projeto:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata dados.json
python manage.py runserver
```

No macOS/Linux, use `source venv/bin/activate` para ativar o ambiente. Deixe o terminal aberto enquanto usa o site. Acesse http://127.0.0.1:8000/ ou http://127.0.0.1:8000/admin/ para o painel. O endereço só funciona no computador em que o servidor está rodando; não abra o arquivo HTML diretamente. No Windows, também é possível executar `iniciar.bat`: ele cria o ambiente e instala as dependências na primeira execução (é necessário Python instalado e acesso à internet), inicia o servidor e abre o navegador. Mantenha a janela aberta e atualize a página se ela abrir antes do servidor ficar pronto.

## Dados e admin de teste

O arquivo `dados.json` contém os registros de 2013 a 2025; o comando `loaddata` acima os carrega no banco criado localmente. Para acessar o admin, execute `python manage.py createsuperuser` e escolha usuário e senha. Não publique o banco com dados de login. A pasta `venv` não é incluída no projeto; caso publique no GitHub sem `.gitignore`, não adicione a pasta `venv` manualmente.

## Rotas da API

| Método | URL | Descrição | Respostas |
|--------|-----|-----------|-----------|
| GET | /api/times/ | Lista os times | 200 |
| POST | /api/times/ | Cadastra um time | 201, 400 |
| GET | /api/times/\<id>/ | Busca um time | 200, 404 |
| PUT | /api/times/\<id>/ | Altera um time | 200, 400, 404 |
| DELETE | /api/times/\<id>/ | Exclui um time | 204, 404 |

POST recebe JSON com `nome`, `ano` (inteiro), `jogadores`, `conquista`, `fonte` (URL) e opcionalmente `favorito` (booleano). PUT aceita os campos a alterar. A API usa JsonResponse e, conforme a apostila, dispensa CSRF para facilitar testes: configuração apenas para estudo local, não para produção.

## Fontes

- [HLTV: melhores times de 2023](https://www.hltv.org/news/37941/top-10-teams-of-2023)
- [HLTV: NAVI, time do ano de 2024](https://www.hltv.org/news/40740/navi-named-team-of-the-year)
- [HLTV: melhores times de 2025](https://www.hltv.org/news/43615/the-top-10-teams-of-2025)
