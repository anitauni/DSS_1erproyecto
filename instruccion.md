# Instrucciones de Desarrollo - DSS_1erproyecto

## Principios Generales

Este documento establece los estándares y buenas prácticas para el desarrollo del proyecto DSS_1erproyecto en Python.

## 1. Legibilidad

- **Nombres descriptivos**: Usar nombres claros y significativos para variables, funciones y clases.
  - ✅ `calcular_promedio_calificaciones()`
  - ❌ `calc_prom()`

- **Comentarios y docstrings**: Documentar el código con docstrings en formato reStructuredText o Google.
  ```python
  def funcion_ejemplo(parametro):
      """
      Descripción breve de la función.
      
      Args:
          parametro: Descripción del parámetro.
          
      Returns:
          Tipo y descripción del retorno.
      """
      pass
  ```

- **Formato de código**: Seguir PEP 8.
  - Máximo 79 caracteres por línea (100 en casos excepcionales).
  - 4 espacios de indentación.
  - Espacios alrededor de operadores.

- **Estructura lógica**: Organizar el código de forma clara y coherente.
  - Funciones cortas y especializadas.
  - Separación clara entre secciones.

## 2. Optimización

- **Estructuras de datos**: Elegir la estructura adecuada según el caso de uso.
  - Listas para colecciones ordenadas.
  - Sets para búsquedas rápidas de unicidad.
  - Diccionarios para búsquedas clave-valor.

- **Evitar redundancias**: No repetir operaciones innecesarias.
  - Cachear resultados cuando sea apropiado.
  - Usar generadores para grandes volúmenes de datos.

- **Complejidad algorítmica**: Preferir algoritmos eficientes.
  - Considerar la complejidad O(n) vs O(n²).
  - Usar librerías optimizadas (NumPy, Pandas) cuando sea necesario.

- **Rendimiento**: Perfilar el código antes de optimizar.
  - Usar herramientas como `cProfile` para identificar cuellos de botella.
  - Priorizar optimizaciones en secciones críticas.

## 3. Estructura del Proyecto

```
DSS_1erproyecto/
├── src/              # Código fuente principal
├── tests/            # Pruebas unitarias
├── docs/             # Documentación
├── requirements.txt  # Dependencias
└── README.md         # Información del proyecto
```

## 4. Estándares Adicionales

- **Control de versiones**: Commits descriptivos y frecuentes.
- **Testing**: Cobertura mínima del 80% en código crítico.
- **Type hints**: Usar anotaciones de tipos para mayor claridad.
  ```python
  def procesar_datos(valores: list[int]) -> dict[str, int]:
      pass
  ```

---

**Última actualización**: 2024
