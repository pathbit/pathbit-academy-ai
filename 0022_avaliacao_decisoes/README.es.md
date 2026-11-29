# pathbit-academy-ai

## 0022_avaliacao_decisoes · Evaluación de modelos de decisión

[Português (Brasil)](README.md) · [English](README.en.md) · [Español](README.es.md)

**Año** 2026 · **ID del artículo** 0022 · **Autor** Eliel Sousa · **Categoría** Inteligencia Artificial / Evaluación y operación

### Resumen

Mide la cobertura, el enrutamiento incorrecto, los errores críticos y la estabilidad de cada decisión.

### Tecnologías y Modelos

Python y su biblioteca estándar. Los informes sintéticos permiten una prueba determinista. El evaluador también lee informes de los modelos del módulo 0021.

### Estructura del Artículo

- `article/` · Artículo y publicaciones.
- `assets/` · Figuras del artículo.
- `data/` · Casos reservados e informes sintéticos.
- `src/` · Evaluador de enrutamiento.

### Cómo Ejecutar

#### Requisitos

Usa [Python 3.10+](https://www.python.org/downloads/). Las pruebas rápidas usan la biblioteca estándar. Ejecuta los comandos desde la raíz del repositorio. En Windows, usa `py -3` en lugar de `python3`.

#### Prueba rápida

```bash
python3 0022_avaliacao_decisoes/src/evaluate.py
python3 0022_avaliacao_decisoes/src/evaluate.py --threshold 0.85
```

En la muestra sintética, 0,70 automatiza seis casos y comete tres errores. Con 0,85, tres casos son automáticos y queda un error.

Para evaluar un modelo, ejecuta el [0021](../0021_decisoes_tipadas/README.es.md) con `--dataset 0022_avaliacao_decisoes/data/holdout.json`. Guarda la salida en un directorio temporal y pásala al evaluador con `--report RUTA`.


La [sección Show-Me-The-Code en portugués](article/ARTICLE.md#show-me-the-code) ejecuta dos evaluaciones reales con Laya en portugués y dos con Kev en inglés. Cada par invierte el orden de las opciones.

### Qué Vas a Aprender

Compara los errores y la cobertura al ajustar el umbral, identifica errores críticos y repite la evaluación con el orden de las opciones invertido.

### Resultados Generados

El evaluador imprime un resumen JSON. Al establecer límites de error y cobertura, el código de salida indica si debe posponerse la automatización.

### Enlaces útiles

- [Artículo en portugués de Brasil](article/ARTICLE.md)
- [Artículo para LinkedIn en portugués de Brasil](article/ARTICLE_LINKEDIN.md)
- [Publicación para LinkedIn en portugués de Brasil](article/POST_LINKEDIN.md)
- [pathbit-academy-ai](https://github.com/pathbit/pathbit-academy-ai)

---

Developed with ❤️ by [Pathbit](https://www.pathbit.com.br/)
