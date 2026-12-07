# Reproducir el Avance 3

Los comandos parten de la raíz. La revisión usa Ubuntu 22.04, ROS 2 Humble, Gazebo Classic 11.10.2 y TurtleBot3 Waffle. El paquete de la misión usa Python 3.10 del sistema con NumPy 1.26, SciPy y scikit-fuzzy. Para repetir el entrenamiento se verificó además Python 3.11 con TensorFlow CPU 2.18.1 y Keras 3.15.1.

## Modelo guardado, curvas y contraste

    python3 -m venv .venv-ml
    source .venv-ml/bin/activate
    python -m pip install -r scripts/final/requirements.txt
    export TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1 TF_ENABLE_ONEDNN_OPTS=0
    python scripts/final/evaluar_modelo.py --resumen
    python scripts/final/verificar.py --keras

El resumen muestra las capas y los 916 parámetros. La evaluación vuelve a cargar el archivo Keras y obtiene validación y prueba. Los historiales y el modelo oficial están en resultados/final y modelos. Si reentrenas, utiliza una copia del repositorio para conservar los pesos y resultados de esta entrega.

    python scripts/final/entrenar.py --origen /ruta/a/cwru

Los registros esperados son 97.mat, 105.mat, 130.mat y 118.mat. El manifiesto de fuentes contiene los SHA-256. El programa puede recuperar los registros oficiales si faltan. Cotejo de la evidencia archivada de MATLAB:

    python scripts/final/auditar_final.py \
      --matlab resultados/avance3/evidencias/paridad_matlab.csv

Para volver a generar el CSV, con MATLAB habilitado:

    matlab -batch "addpath('matlab/final'); verificar_caracteristicas"

## Compilación y simulación nominal

En una terminal nueva, con ROS y Gazebo instalados:

    source /opt/ros/humble/setup.bash
    python3 -m venv --system-site-packages .venv-ros
    source .venv-ros/bin/activate
    export PYTHONNOUSERSITE=1
    python -m pip install 'numpy==1.26.4' 'scipy==1.13.1' 'scikit-fuzzy==0.5.0'
    export ROS_DOMAIN_ID=70 ROS_LOCALHOST_ONLY=1
    colcon build --base-paths ros2_ws/src --packages-select agv_avance3
    source install/setup.bash
    mkdir -p resultados/reproduccion
    MISION="resultados/reproduccion/mision_$(date +%Y%m%d_%H%M%S).jsonl"
    ros2 launch agv_avance3 avance3.launch.py gui:=true video:=false registro:="$MISION"
    python scripts/final/validar_gazebo.py "$MISION"

Elija un dominio libre y un nombre de registro nuevo por corrida. La misión termina tras tres rondas. En otro terminal del mismo dominio se pueden observar /diagnostico, /ruta_priorizada y rqt_graph.

    ENSAYOS="resultados/reproduccion/acople_$(date +%Y%m%d_%H%M%S).jsonl"
    ros2 launch agv_avance3 avance3.launch.py gui:=false ensayos:=true registro:="$ENSAYOS"
    python scripts/final/validar_ensayos.py "$ENSAYOS"

Los 15 ensayos reinician la pose en E1. No reutilizan las 15 visitas de la misión como denominador.

## Informe y video

Para regenerar el PDF, ejecutar desde entrega_final:

    tectonic informe.tex

En Overleaf se usa la clase IEEEtran. La fuente del informe espera las figuras relativas de resultados/avance3. En XeTeX se puede usar Times New Roman con los cuatro archivos de fuente legítimos en la carpeta tipografia junto a informe.tex. La compilación sin esos archivos usa una familia compatible con Times. Las fuentes del sistema no se distribuyen con el repositorio.

El máster visual de la revisión 3 dura 479,45 s y se grabó en 1920 × 1080. En la terminal lateral se escribe y ejecuta el comando de validación y se leen los resultados. La toma de la misión empieza antes del comando de lanzamiento y sigue hasta completar las tres rondas de Gazebo con telemetría ROS 2 a ritmo nominal. La guía PDF indica el orden de narración y los puntos de entrada de las cuatro voces. Para recodificar una captura propia de hasta ocho minutos conservando su ritmo:

    bash entrega_final/exportar_video.sh grabacion.mkv video_1080p.mp4

Para la entrega académica, el enlace en el README debe abrir la versión narrada con acceso para el docente.
