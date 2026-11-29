# Corrigir importação e dependências no Google Colab

[English](SOLUCAO_ERRO_COLAB.en.md) · [Español](SOLUCAO_ERRO_COLAB.es.md)

## Erro de importação de `google.colab`

Se uma célula com `from google.colab import userdata` retorna `ModuleNotFoundError: No module named 'google'`, confira onde o notebook está rodando. Essa importação pertence ao runtime do Colab. Em Jupyter local, siga o README do laboratório para configurar a opção de inferência. No Colab, selecione um runtime hospedado do Colab para usar os segredos do serviço. [FAQ do Colab](https://research.google.com/colaboratory/faq.html)

Alguns notebooks da coleção inicializam a credencial na primeira célula. Se a célula inicial concluiu a configuração, pule uma célula antiga que repete a leitura da chave. Para a opção Groq Cloud, você também pode definir `GROQ_API_KEY` no ambiente da sessão ou usar a entrada oculta abaixo. [Console da Groq](https://console.groq.com/keys)

```python
import os
from getpass import getpass

if not os.environ.get("GROQ_API_KEY"):
    api_key = getpass("Enter your Groq API key: ").strip()
    if not api_key:
        raise ValueError("GROQ_API_KEY is required for the Groq Cloud path.")
    os.environ["GROQ_API_KEY"] = api_key
    del api_key

print("GROQ_API_KEY is set for this session.")
```

## Conflito de versões do `tqdm`

Em um runtime antigo, `tqdm 4.66.1` entrou em conflito com `datasets 4.0.0` (requer `tqdm>=4.66.3`) e `dataproc-spark-connect 0.8.3` (requer `tqdm>=4.67`). Se encontrar esse mesmo conflito, substitua a versão antiga na célula de instalação. Rode os comandos antes de importar os pacotes.

```ipython
%pip install --upgrade "tqdm>=4.67"
%pip check
```

As aspas mantêm `>=` no argumento da instalação. Se um pacote já foi importado, reinicie o runtime após a instalação. Se `pip check` ainda apontar conflito, compare as restrições com as dependências do laboratório e tente novamente em um runtime limpo. [Comando %pip no IPython](https://ipython.readthedocs.io/en/stable/interactive/magics.html#magic-pip) · [Sintaxe de requisitos do pip](https://pip.pypa.io/en/stable/reference/requirement-specifiers/)

Use as versões documentadas no laboratório. Para instalar de um `requirements.txt`, disponibilize esse arquivo no sistema de arquivos do runtime. [Catálogo e guias dos laboratórios](../README.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
