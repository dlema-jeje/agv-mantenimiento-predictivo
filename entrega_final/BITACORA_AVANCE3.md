# Bitácora de verificación del Avance 3

El Proyecto 4 integra priorización por reglas, acople Mamdani y diagnóstico de vibración por MLP en ROS 2 Humble y Gazebo Classic. El informe, el guion y los resultados corresponden a la versión publicada del Grupo 4.

## Resultados y trazabilidad

| Comprobación | Resultado | Evidencia |
| --- | --- | --- |
| Compilación y pruebas | Paquete ROS 2 compilado con colcon y 76 pruebas aprobadas. | colcon.log, pytest.log |
| Modelo guardado | 916 parámetros. Validación 54/55 (98,18 %) y prueba 55/55. Los pesos de Keras conservaron su SHA-256 interno al corregir la serialización para Python 3.10. | modelo_guardado.json, verificacion_keras.json, reentrenamiento.json |
| Ensayo independiente de acople | Tres escenarios en E1 con cinco intentos por escenario. 15/15 dentro de tolerancia. | ensayos_acople.jsonl, ensayos_acople_resumen.json |
| Misión con GUI | Tres rondas y 15 visitas con cero reintentos. Máximos de 9,11 mm y 3,88°. Los primeros destinos fueron E3, E2 y E5. Los 15 diagnósticos se asociaron al identificador de visita. | mision_nominal.jsonl, mision_nominal_resumen.json, telemetria_ros2.jsonl |
| Contraste de características | Se verificaron cinco ventanas y nueve atributos. La salida MATLAB archivada y Python coincidieron dentro del 0,1 % en los 45 valores. | auditoria_matlab.json, paridad_matlab_detalle.csv |
| Video publicado | Duración local de 479,493 s en 1080p. Se comprobó la decodificación, la presencia de audio en los 22 bloques y la concordancia de la imagen con la captura original. | verificacion_video_final.json, auditoria_captura_original.json, cronologia_video.json |

El CSV de MATLAB se cotejó con las mismas cinco ventanas. Se conservó la salida archivada porque la licencia local estaba vencida al repetir la revisión. La paridad NumPy–SciPy se reprodujo en Ubuntu.

Los archivos de la tabla se encuentran en [evidencias](../resultados/avance3/evidencias/). [Ver el video narrado en YouTube](https://youtu.be/_wAbilwJ3qY).

## Comprobaciones rápidas

    python -m pytest -q tests
    python scripts/final/evaluar_modelo.py --resumen
    python scripts/final/validar_ensayos.py resultados/avance3/evidencias/ensayos_acople.jsonl
    python scripts/final/validar_gazebo.py resultados/avance3/evidencias/mision_nominal.jsonl
    python scripts/final/auditar_final.py --matlab resultados/avance3/evidencias/paridad_matlab.csv

Para repetir la corrida, consulta [compilación y video](COMPILACION_Y_VIDEO.md). El monitor lee los tópicos ROS 2 de la misión y los acoples confirmados. Úsalo en una segunda terminal con el mismo dominio ROS y con el directorio del archivo rondas.jsonl.

    python resultados/avance3/evidencias/monitor_telemetria.py resultados/reproduccion/mi_corrida
