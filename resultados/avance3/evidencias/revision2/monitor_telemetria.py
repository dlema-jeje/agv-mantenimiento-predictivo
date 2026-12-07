"""Muestra telemetría de la misión ROS 2 y las confirmaciones del supervisor."""
import json
import math
from pathlib import Path
import sys
import time

import rclpy
from nav_msgs.msg import Odometry
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Range
from std_msgs.msg import String

ROOT = Path(sys.argv[1])
CLASES = {"normal": "normal", "inner_race": "pista interna",
          "outer_race": "pista externa", "ball": "bola"}
CYAN = "\033[1;36m"
YELLOW = "\033[1;33m"
GREEN = "\033[1;32m"
NORMAL = "\033[0m"


def reloj(est):
    return est.sec + est.nanosec * 1e-9


def ruta(info):
    return " > ".join(e["estacion"] for e in info)


def main():
    rclpy.init()
    nodo = rclpy.create_node("telemetria_avance3")
    estado = {"odom": None, "rangos": {}, "diag": None, "ruta": None}
    entidades = []

    def recibir_rango(msg, lado):
        estado["rangos"][lado] = (reloj(msg.header.stamp), float(msg.range),
                                   float(msg.min_range), float(msg.max_range))

    def recibir_json(msg, campo):
        try:
            estado[campo] = json.loads(msg.data)
        except json.JSONDecodeError:
            return

    entidades.append(nodo.create_subscription(Odometry, "/odom",
                     lambda m: estado.update(odom=m), qos_profile_sensor_data))
    for lado in ("fi", "fd"):
        entidades.append(nodo.create_subscription(Range, f"/rango_{lado}",
                         lambda m, lado=lado: recibir_rango(m,lado), 10))
    for campo, topico in (("diag", "/diagnostico"), ("ruta", "/ruta_priorizada")):
        entidades.append(nodo.create_subscription(String, topico,
                         lambda m, campo=campo: recibir_json(m,campo), 10))

    ruta_log = ROOT / "rondas.jsonl"
    auditar = ROOT / "telemetria_ros2.jsonl"
    cuadro = 0
    siguiente = 0.
    try:
        with auditar.open("w",encoding="utf-8",buffering=1) as archivo:
            while rclpy.ok():
                rclpy.spin_once(nodo, timeout_sec=.025)
                tiempo = time.monotonic()
                if tiempo < siguiente:
                    continue
                siguiente = tiempo + .22
                lineas = []
                lineas.append(f"{CYAN}GAZEBO 11  /  ROS 2 HUMBLE{NORMAL}")
                lineas.append("Telemetría recibida en vivo")
                lineas.append("=" * 41)
                odom = estado["odom"]
                actual = {}
                if odom is not None:
                    velocidad = odom.twist.twist
                    t_sim = reloj(odom.header.stamp)
                    lineas.append(f"/odom   t {t_sim:6.1f} s   v {velocidad.linear.x:+.3f} m/s")
                    lineas.append(f"        giro {velocidad.angular.z:+.3f} rad/s")
                    actual.update(t_sim=t_sim, v_m_s=velocidad.linear.x, omega_rad_s=velocidad.angular.z)
                else:
                    lineas.extend(["/odom   esperando primera lectura", ""])
                rangos=estado["rangos"]
                pares=(rangos.get("fi"),rangos.get("fd"))
                validos = all(par and par[2] < par[1] < par[3] for par in pares)
                if validos and abs(pares[0][0]-pares[1][0]) < 1e-8:
                    izq,der=pares[0][1],pares[1][1]
                    ed=(izq+der)*.5-.10
                    et=math.degrees(math.atan((izq-der)/.20))
                    lineas.append(f"/rangos  I {izq:.3f} m  D {der:.3f} m")
                    lineas.append(f"Escaneo  ed {ed*1000:+.1f} mm   eθ {et:+.1f}°")
                    actual.update(fi_m=izq,fd_m=der,ed_escaneo_m=ed,et_escaneo_deg=et)
                else:
                    lineas.extend(["/rangos   esperando el par válido","Escaneo   valores según posición"])
                diagnostico = estado["diag"]
                if diagnostico is None:
                    lineas.append("/diagnostico   esperando visita")
                else:
                    clase=CLASES[diagnostico["clase"]]
                    conf=diagnostico["confianza"]*100
                    lineas.append(f"/diagnostico {diagnostico['estacion']}  {clase:13} {conf:5.1f}%")
                    actual["diagnostico"] = diagnostico
                plan = estado["ruta"]
                if plan is not None:
                    lineas.append(f"/ruta_priorizada   ronda {plan['ronda']}")
                    lineas.append(f"Pendientes  {ruta(plan['plan']) or 'ninguna'}")
                    actual["ruta"] = plan
                else:
                    lineas.extend(["/ruta_priorizada   esperando plan",""])
                lineas.extend(["", f"{CYAN}ACOPLES CONFIRMADOS  |  ed mm / eθ °{NORMAL}"])
                registros=[]
                if ruta_log.exists():
                    for linea in ruta_log.read_text(encoding="utf-8").splitlines():
                        try:
                            registros.append(json.loads(linea))
                        except json.JSONDecodeError:
                            continue
                visitas=0
                for e in registros:
                    if e["tipo"] == "plan":
                        lineas.append(f"{CYAN}RONDA {e['ronda']}{NORMAL}  {ruta(e['plan'])}")
                    elif e["tipo"] == "visita":
                        visitas += 1
                        clase=CLASES[e["clase"]]
                        color=YELLOW if e["clase"]!="normal" else ""
                        lineas.append(f"{e['estacion']}  {color}{clase:13}{NORMAL} {e['ed_m']*1000:+5.1f} {e['et_deg']:+5.1f}")
                    elif e["tipo"] == "intento_fallido":
                        lineas.append(f"{YELLOW}Reintento en {e['estacion']}{NORMAL}")
                    elif e["tipo"] == "interrupcion":
                        lineas.append(f"{YELLOW}Interrupción en el supervisor{NORMAL}")
                if visitas == 15:
                    lineas.append(f"{GREEN}15 acoples confirmados{NORMAL}")
                sys.stdout.write("\033[?25l\033[H" + "\n".join("\033[2K"+l for l in lineas) + "\033[J")
                sys.stdout.flush()
                if cuadro % 2 == 0 and actual:
                    archivo.write(json.dumps({"t_epoch_s":time.time(),**actual},allow_nan=False)+"\n")
                cuadro += 1
    except KeyboardInterrupt:
        pass
    finally:
        nodo.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == "__main__":
    main()
