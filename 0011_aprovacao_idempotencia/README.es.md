# pathbit-academy-ai

## 0011_aprovacao_idempotencia

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año:** 2026\
**ID del artículo:** 0011\
**Autor:** Eliel Sousa\
**Categoría:** Inteligencia Artificial / Aprobación humana e idempotencia en agentes

<a id="0011---aprobación-humana-e-idempotencia-en-agentes"></a>

<a id="0011--aprobación-humana-e-idempotencia-en-agentes"></a>

---

### Resumen

Propón un ticket de soporte, registra una decisión humana y repite la ejecución de forma segura en una base SQLite local.

---

### Tecnologías y Modelos Utilizados

- `Python`, `SQLite`, `JupyterLab`

---

### Estructura del Artículo

- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [`src/`](src/) - Código del laboratorio.
- [`notebooks/`](notebooks/) - Cuaderno interactivo.

---

### Cómo Ejecutar

#### Requisitos previos

<a id="software-obligatorio"></a>

Instala [Python 3.10 o posterior](https://www.python.org/downloads/). El ejemplo de terminal usa el módulo SQLite de la biblioteca estándar. Para `mktemp`, usa un shell compatible con POSIX, como Bash o zsh.

#### Inicio rápido

Ejecuta los comandos desde la carpeta de este laboratorio.

```bash
database="$(mktemp -d)/agent.sqlite"
python3 src/main.py --base "$database" propor request-42 --titulo "Checkout unavailable" --prioridade alta
python3 src/main.py --base "$database" executar request-42
python3 src/main.py --base "$database" decidir request-42 aprovar --operador on-call
python3 src/main.py --base "$database" executar request-42
python3 src/main.py --base "$database" executar request-42
python3 src/main.py --base "$database" consultar request-42
```

La primera ejecución debe fallar. Tras la aprobación, los dos intentos devuelven el mismo identificador `chamado`. Para probar un rechazo, crea otra propuesta y usa `decidir <solicitud> rejeitar --operador on-call`. Los flags y las claves de salida de la CLI están en portugués.

#### Otras formas de ejecución

Para usar el cuaderno, instala las dependencias en un entorno virtual e inicia Jupyter.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab notebooks/aprovacao_idempotencia.ipynb
```

---

### Qué vas a aprender

1. Distinguir propuesta, aprobación y ejecución y comprobar que una repetición devuelve el mismo ticket.

---

### Enlaces útiles

- [Artículo completo (PT-BR)](article/ARTICLE.md) · [Código fuente](src/main.py)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md) · [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Artículo completo (PT-BR)](article/ARTICLE.md)
- [Artículo para LinkedIn (PT-BR)](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn (PT-BR)](article/POST_LINKEDIN.md)
- [Cuaderno (PT-BR)](notebooks/aprovacao_idempotencia.ipynb)
- [Repositorio](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
