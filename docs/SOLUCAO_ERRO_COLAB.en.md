# Fix Google Colab import and dependency errors

[Português (Brasil)](SOLUCAO_ERRO_COLAB.md) · [Español](SOLUCAO_ERRO_COLAB.es.md)

## Import error for `google.colab`

If a cell with `from google.colab import userdata` returns `ModuleNotFoundError: No module named 'google'`, check where the notebook is running. This import belongs to the Colab runtime. In local Jupyter, follow the lab README to configure your inference option. Inside Colab, select a hosted Colab runtime to use Colab Secrets. [Colab FAQ](https://research.google.com/colaboratory/faq.html)

Some notebooks in the collection initialize the credential in the first cell. If that cell completed setup, skip an older cell that reads the key again. For the Groq Cloud option, you can also set `GROQ_API_KEY` in the session environment or use the hidden input below. [Groq Console](https://console.groq.com/keys)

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

## Version conflict for `tqdm`

An earlier runtime had `tqdm 4.66.1`, which conflicted with `datasets 4.0.0` (requires `tqdm>=4.66.3`) and `dataproc-spark-connect 0.8.3` (requires `tqdm>=4.67`). If you encounter that conflict, replace the old version in the installation cell. Run the commands before importing the packages.

```ipython
%pip install --upgrade "tqdm>=4.67"
%pip check
```

The quotes keep `>=` inside the install argument. If a package was already imported, restart the runtime after installation. If `pip check` still reports a conflict, compare its constraints with the lab dependencies and retry in a clean runtime. [IPython %pip command](https://ipython.readthedocs.io/en/stable/interactive/magics.html#magic-pip) · [pip requirement syntax](https://pip.pypa.io/en/stable/reference/requirement-specifiers/)

Use the versions documented in the lab. To install from `requirements.txt`, make the file available in the runtime filesystem. [Catalog and lab guides](../README.en.md)

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
