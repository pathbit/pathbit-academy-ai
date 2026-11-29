# pathbit-academy-ai

## 0021_decisoes_tipadas · Modelos de decisión para el soporte

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año** 2026 · **ID del artículo** 0021 · **Autor** Eliel Sousa · **Categoría** Inteligencia Artificial / Decisiones tipadas

### Resumen

Clasifica seis solicitudes ficticias con una regla local y prueba la misma pregunta con Laya, Jev o Kev.

### Tecnologías y Modelos

Python y su biblioteca estándar. Laya 0.5.6 para inferencia local, API de TypeSafe para Jev y un servidor local para Kev.

### Estructura del Artículo

- `article/` · Artículo y publicaciones.
- `assets/` · Figuras del artículo.
- `data/` · Solicitudes ficticias, colas esperadas y criterios de enrutamiento.
- `src/` · Ejecutor de clasificación.

### Cómo Ejecutar

#### Requisitos

Usa [Python 3.10+](https://www.python.org/downloads/). Las pruebas rápidas usan la biblioteca estándar. Ejecuta los comandos desde la raíz del repositorio. En Windows, usa `py -3` en lugar de `python3`.

#### Prueba rápida

```bash
python3 0021_decisoes_tipadas/src/route_tickets.py --case negation
python3 0021_decisoes_tipadas/src/route_tickets.py --case mixed
```

La regla envía `negation` a `billing`. El resultado esperado es `technical`. El caso `mixed` va a `review`.

Laya descarga su checkpoint multilingüe al ejecutarse por primera vez. Para Jev, configura `TYPESAFE_API_KEY` en el entorno. Para Kev, inicia el servidor de la ficha del modelo en el puerto 8008 de loopback. El comando de Kev usa una muestra en inglés. Empieza con solicitudes ficticias.

Usa [uv](https://docs.astral.sh/uv/getting-started/installation/) y Bash o Zsh para preparar el entorno de Laya.

```bash
uv venv --python "$(command -v python3)" .venv
uv pip install --python .venv/bin/python 'laya==0.5.6'
export LAYA_REVISION=ad9acb9735027bc4eabc1dfb2a15d58bfec0c772
.venv/bin/python 0021_decisoes_tipadas/src/route_tickets.py --backend laya --case negation --require-inference
python3 0021_decisoes_tipadas/src/route_tickets.py --backend jev --case negation --require-inference
python3 0021_decisoes_tipadas/src/route_tickets.py --backend kev --language en \
  --dataset 0021_decisoes_tipadas/data/tickets.en.json --case negation --require-inference
```

[Laya](https://github.com/NandhaKishorM/laya) · [Jev](https://docs.typesafe.ai/primitives/choice) · [Kev-0.8B](https://github.com/jaredpalmer/kev/blob/main/docs/model-cards/kev-0.8b.md)

### Qué Vas a Aprender

Define opciones tipadas, compara una regla con un modelo y distingue la cola sugerida de la ruta aceptada por la política.

### Resultados Generados

Cada ejecución imprime un informe JSON con una decisión por solicitud. Redirige la salida a un directorio temporal para comparar ejecuciones.

### Enlaces útiles

- [Artículo en portugués de Brasil](article/ARTICLE.md)
- [Artículo para LinkedIn en portugués de Brasil](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn en portugués de Brasil](article/POST_LINKEDIN.md)
- [pathbit-academy-ai](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
