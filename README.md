# THIALLISSON STORE V1

## Arquivos
- `app.py`: aplicativo Streamlit.
- `requirements.txt`: dependências.

## Rodar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Configurar senha no Streamlit Community Cloud
Em **App settings > Secrets**, adicione:

```toml
STORE_PASSWORD = "coloque-sua-senha-aqui"
```

Não coloque a senha diretamente no código nem compartilhe o arquivo de Secrets.

## Publicar
1. Crie um repositório privado no GitHub.
2. Envie `app.py` e `requirements.txt`.
3. Conecte o repositório ao Streamlit Community Cloud.
4. Configure `STORE_PASSWORD` nos Secrets do aplicativo.

## Observação sobre armazenamento
A V1 salva os projetos em `data/projects.json`. O armazenamento local do Streamlit Community Cloud pode ser temporário; portanto, esta versão serve para protótipo/teste. Para garantir que os cadastros permaneçam após reinicializações, será necessário adicionar armazenamento persistente numa próxima versão.
