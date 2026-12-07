# MEC451 · Proyecto 4 · Grupo 4 · Avance 3

Simulación de un AGV para inspeccionar cinco estaciones, confirmar el acople, clasificar la vibración y actualizar la prioridad de la ruta.

- [Informe IEEE](../resultados/MEC451_P4_Grupo4_Avance3.pdf)
- [Guion de narración por rol](Guion_video_MEC451_P4_Grupo4_Avance3.pdf)
- [Bitácora y resultados verificables](BITACORA_AVANCE3.md)
- [Compilación, reproducción y video](COMPILACION_Y_VIDEO.md)
- [Evidencias de la entrega](../resultados/avance3/evidencias/)

## Resultados de la revisión 3

| Criterio | Resultado del 6 de diciembre de 2026 |
| --- | --- |
| MLP en validación | 54/55 (98,18 %). La variante de una capa obtuvo 89,09 %. |
| MLP en prueba | 55/55 (100 %) de 55 ventanas temporales de cuatro registros CWRU a 0 hp. |
| Acople, escenarios 1 a 3 | 5/5 frontal, 5/5 a 15° y 5/5 con residual de 3 cm y 10°. |
| Misión nominal en Gazebo | 15 acoples en 3 rondas, 0 reintentos. Máximos de 9,11 mm y 3,88°. |
| Reacción de la ruta | Primer destino E3 → E2 → E5, según el último diagnóstico. |
| Contraste MATLAB/Python | 45/45 valores bajo 0,1 % al auditar la salida MATLAB archivada. |
| Verificación del código | 1 paquete ROS 2 compilado y 76 pruebas aprobadas. |

## Video de revisión

El máster visual revisado de 7:59 está en la carpeta local de la revisión 3 con el nombre MEC451_P4_Grupo4_Avance3_video.mp4. En 0:49 se escribe el comando de evaluación en una terminal lateral y se leen los resultados del modelo guardado. En 1:06,76 se ejecuta el lanzamiento de ROS 2. La misma toma registra la apertura de Gazebo y las tres rondas a velocidad nominal. La terminal muestra en vivo odometría, rangos, diagnóstico y ruta, con tarjetas de aporte por rol. El grupo graba las voces, las añade según el guion y coloca el enlace de YouTube no listado o Drive para el docente en esta sección.

El archivo Video_Avance_3.mp4 publicado en la revisión anterior es un antecedente. Los resultados del informe etiquetado avance3-r3 corresponden a la toma nueva y su telemetría.
