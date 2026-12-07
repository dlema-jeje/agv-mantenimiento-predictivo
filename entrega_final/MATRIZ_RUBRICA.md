# Cotejo de la revisión 3 con las rúbricas del Proyecto 4

## Informe técnico

| Criterio de la hoja P4 AGV | Dónde se verifica |
| --- | --- |
| Formato IEEE y estructura, 10 puntos | Portada con logo y jerarquía del modelo visual. Cuerpo IEEE tamaño carta, Times New Roman y dos columnas. Resumen de 174 palabras y seis palabras clave. Secciones I a VI, figuras y tablas citadas, ecuaciones numeradas y anexo de contribución. |
| Sistema, IA clásica y difuso, 10 puntos | III-A a III-C. Grafo de ROS 2, matriz de distancias, reglas del priorizador, 25 reglas Mamdani, geometría y correcciones de giro y rangos. |
| Diseño de la red, 24 puntos | II-C y III-D. Tabla de capas 9–32–16–4, 916 parámetros, Dropout de 0,20, separación temporal y uso de curtosis, cresta y bandas. |
| Entrenamiento y validación, 24 puntos | III-E y IV-A. Adam, 100 épocas, lotes de 32, parada temprana, curvas y diagnóstico. La variante de dos capas alcanzó 98,18 % en validación. |
| Evaluación e integración, 16 puntos | III-F y IV-B. Matriz 4 × 4, precisión y sensibilidad, única confusión en validación, tópicos e inferencia. El cotejo MATLAB/Python documenta 45 valores bajo el umbral. |
| Prueba y criterios mínimos, 8 puntos | IV-C. Tabla de tres rondas, 15/15 ensayos independientes de acople y 55/55 ventanas de prueba. Los primeros destinos fueron E3, E2 y E5. |
| Discusión, conclusiones y referencias, 8 puntos | V, VI y referencias. Límites de la planta simulada y de CWRU a una sola carga. Cuatro conclusiones con números y 12 referencias, incluidas las de Russell y Norvig, Goodfellow et al. y Alpaydin. |

La asignación del grupo identifica cuatro personas para cinco roles. Diego Lema cubre integración y datos, pruebas y documentación. Los correos institucionales y el enlace con acceso para el docente se completan con los datos del grupo y la versión narrada.

## Video de revisión

| Criterio de la hoja P4 AGV | Evidencia |
| --- | --- |
| Diseño, 24 puntos | 0:14–0:37. Resumen real del modelo guardado, parámetros, justificación de la MLP y grafo de la arquitectura ROS 2. |
| Entrenamiento y validación, 24 puntos | 0:37–1:00. Curvas de las dos arquitecturas con diagnóstico escrito. Desde 0:49, escritura y ejecución del comando en terminal. La salida de validación se ve en 0:55,27 y confirma 54/55 y 98,18 %. |
| Evaluación e integración, 32 puntos | Desde 1:00. Matriz 4 × 4 y terminal con el comando de ROS 2, ejecutado en 1:06,76. La toma continua incluye la apertura de Gazebo y las tres rondas hasta 7:40,30. La terminal muestra odometría, rangos, diagnóstico y ruta en vivo. El cierre muestra el orden de las visitas y los acoples por ronda junto con las metas. |
| Narración y participación, 10 puntos | El guion asigna un parlamento sobre su aporte a cada uno de los cuatro integrantes y los relaciona con eventos de la simulación. Las voces del grupo se montan sobre el máster. |
| Requisitos técnicos, 10 puntos | 1920 × 1080, MP4 H.264, 479,45 s. Tres rondas a ritmo nominal y sin cortes internos. Al entregar, corresponde añadir el audio y comprobar el enlace de YouTube o Drive. |

La [bitácora](BITACORA_AVANCE3.md) identifica los registros de prueba. Los tiempos exactos de la revisión 3 quedan en [cronologia_video.json](../resultados/avance3/evidencias/revision3/cronologia_video.json).
