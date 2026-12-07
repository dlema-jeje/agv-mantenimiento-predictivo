# Bitácora de verificación · MEC451, Proyecto 4, Grupo 4

Revisión del 6 de diciembre de 2026 en Ubuntu 22.04 sobre WSL2. Punto de partida b1aeeeb de avance3-final. El trabajo se hizo en una copia de trabajo independiente para conservar los CSV MATLAB que estaban en la carpeta de la grabación anterior.

## Secuencia de trabajo

| Paso | Acción y resultado | Evidencia |
| --- | --- | --- |
| 1 | Cotejo del informe inicial, el formato IEEE, la guía de video, las rúbricas P4 y la asignación de roles. Se corrigieron estructura, resumen, numeración, tabla de criterios, figuras y anexo. | Informe PDF, informe.tex y MATRIZ_RUBRICA.md |
| 2 | Compilación de agv_avance3 con colcon. Se ejecutó la suite completa dos veces, también después de ajustar el tránsito. Resultado final: 76 pruebas aprobadas. | colcon.log, pytest.log |
| 3 | Auditoría de particiones y escalamiento. Reentrenamiento aislado con los cuatro MAT locales, semilla 451 y TensorFlow CPU 2.18.1. Se repitieron las métricas al redondeo reportado. | reentrenamiento.json y datos/final/fuentes.json |
| 4 | El modelo Keras usaba campos vacíos de serialización que rechazaba Keras con Python 3.10. Se normalizaron esos campos y se comprobó el mismo SHA-256 interno de pesos. Se añadió una evaluación del archivo guardado y se verificó en Python 3.10 y 3.11. | modelo_guardado.json, modelo_guardado_python310.json y verificacion_keras.json |
| 5 | Replay con ROS 2, dos nodos de adquisición y diagnóstico y 15 respuestas correlacionadas por ID. Primer destino E3, E2, E5. | replay_ros2.json |
| 6 | Ensayos de acople en E1 desde el paquete compilado con Gazebo. Cinco por escenario, sin reintentos. Se alcanzaron 5/5 frontal, 5/5 con 15° y 5/5 con residual de 3 cm y 10°. | ensayos_acople.jsonl y ensayos_acople_resumen.json |
| 7 | Se ajustó el tránsito y la retirada a 0,24 y 0,19 m/s y el giro de navegación a 1,45 rad/s para completar la toma nominal. Se conservaron 1000 pasos de física por segundo, paso de 1 ms, rangos, reglas Mamdani y tolerancias de 1 cm y 5° sostenidas un segundo. | inspeccionar.py y mision_nominal_resumen.json |
| 8 | Misión real de simulación con GUI. Completó tres rondas, 15 acoples y cero reintentos. Máximos de 9,64 mm y 3,63°, lateral de 16,67 mm y acople medio de 9,24 s simulados. El lanzamiento duró 392,95 s de pared. | mision_nominal.jsonl, mision_nominal.log y mision_nominal_resumen.json |
| 9 | MATLAB R2026b instalado devolvió error de licencia vencida. Se recuperaron los CSV de la ejecución de MATLAB anterior y se verificaron con el auditor Python. El máximo relativo fue 5,90 × 10⁻¹³ % y los 45 valores quedaron bajo 0,1 %. La prueba nueva NumPy–SciPy obtuvo 2,43 × 10⁻¹³ %. | auditoria_matlab.json y paridad_matlab_detalle.csv |
| 10 | Se capturaron los nodos y tópicos observados mediante rqt_graph. La vista enfocada conserva sus conexiones principales a partir de dos instantáneas del mismo proceso. | rqt_graph_completo.dot, rqt_graph_continuidad.dot y rqt_graph_enfocado.dot |
| 11 | Se integró el máster visual de 477 s con arquitectura, curvas, evaluación del archivo guardado, matriz, toma continua y criterios de cierre. La decodificación completa y la revisión de fotogramas confirmaron MP4 H.264, 1920 × 1080 y pista AAC silenciosa para montar las voces del grupo. | video_ffprobe.json, guion PDF y máster visual local |

Los nombres de evidencia de la tabla corresponden a resultados/avance3/evidencias, salvo los archivos de código y documentación indicados. La suma de los pesos del modelo corresponde a 916 parámetros y a 3664 bytes en float32. SHA-256 del archivo interno model.weights.h5: 145ab351a309a7207d68a27167e5b350a525878184dbabd9d5263adc4ceee668.

## Comprobaciones rápidas

    python -m pytest -q tests
    python scripts/final/evaluar_modelo.py --resumen
    python scripts/final/validar_ensayos.py resultados/avance3/evidencias/ensayos_acople.jsonl
    python scripts/final/validar_gazebo.py resultados/avance3/evidencias/mision_nominal.jsonl
    python scripts/final/auditar_final.py --matlab resultados/avance3/evidencias/paridad_matlab.csv

Para colcon, replay y una corrida nueva, consultar COMPILACION_Y_VIDEO.md. Los 15 ensayos de acople y las 15 visitas de misión son conjuntos distintos. El 100 % de prueba corresponde a ventanas disjuntas de cuatro registros a 0 hp. La fase real requerirá pruebas con sensores y máquinas propios.

## Preparación de la entrega académica

La captura del grupo registra cuatro personas para cinco roles, con Diego Lema en integración y en datos, pruebas y documentación. El guion da tiempos y parlamentos para las cuatro voces. El enlace con acceso para el docente corresponde a la versión narrada. Los correos institucionales no se incluyeron porque no figuraban en los materiales.

## Revisión 2 del informe y del video

1. Se cotejaron la portada del modelo visual, el formato docente y los criterios de la hoja P4 AGV. Se incorporó el logo ECOTEC del adjunto, una portada centrada y la tabla de contribución. El cuerpo se mantuvo en la plantilla IEEE de dos columnas y la versión completa suma siete páginas con portada y anexo.
2. Se repitió la misión con GUI a reloj nominal y sin cambios en el controlador. La terminal leyó odometría, rangos, diagnósticos y planes del grafo de ROS 2. Los errores instantáneos de escaneo aparecen arriba y los errores aceptados por el supervisor quedan en el historial de acoples.
3. Se verificaron tres rondas y 15 acoples con cero reintentos. Los máximos de la nueva toma fueron 9,06 mm y 4,86°, con 16,57 mm laterales y 9,40 s simulados de promedio por acople. El lanzamiento completo duró 404,65 s de pared. El informe, el MP4 y el guion de esta revisión usan esta corrida.
4. El montaje conserva un bloque continuo de 400,45 s de Gazebo. El resumen Keras y la evaluación con el modelo guardado salen de las ejecuciones grabadas en terminal. El guion relaciona las intervenciones de IA clásica, Mamdani, integración, diagnóstico y validación con los eventos visibles. La edición completa dura 479,45 s.
5. Los registros nuevos están en resultados/avance3/evidencias/revision2. La matriz de rúbrica señala las secciones de informe y marcas de video. Para la entrega docente, el grupo aporta sus cuatro voces y el enlace a la versión narrada.

Para activar la terminal de la captura en una corrida nueva, use un directorio nuevo, mantenga el mismo ROS_DOMAIN_ID para ambos procesos y haga que el lanzamiento escriba el registro rondas.jsonl dentro de ese directorio.

    python resultados/avance3/evidencias/revision2/monitor_telemetria.py resultados/reproduccion/mi_corrida


## Revisión 3 del video y cotejo con el informe

1. Se grabó en una terminal lateral la escritura y ejecución de python scripts/final/evaluar_modelo.py --conjunto val. La salida del modelo guardado confirmó 54/55, 98,18 % de exactitud y pérdida de 0,09864.
2. El comando de lanzamiento de ROS 2 se ve completo en la terminal. La misma toma captura el arranque de Gazebo y las tres rondas a velocidad nominal. Los 15 diagnósticos están correlacionados por identificador de visita y los primeros destinos fueron E3, E2 y E5.
3. La misión tuvo 15 acoples, cero reintentos y máximos de 9,11 mm y 3,88°. La desviación lateral máxima fue 11,78 mm, el acople medio 9,02 s simulados y el lanzamiento completo 394,59 s de pared. El informe y el video usan esas mediciones.
4. Se conservaron las marcas de las 22 intervenciones del guion. La página final indica las marcas de los eventos en la nueva toma. El cierre contiene las tres rutas completas y sus errores máximos.
5. El MP4 dura 479,45 s en 1920 × 1080. La auditoría comparó sus fotogramas con las dos grabaciones. El máster local conserva silencio para montar las voces del grupo.

Las pruebas de la revisión 3 quedan en [evidencias/revision3](../resultados/avance3/evidencias/revision3).
