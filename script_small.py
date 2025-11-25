import os
import random
import re
import zlib
import base64
import time
import requests

# ========
# DATOS BASE
# ========

sistemas = [
    "Sistema de Gestión de Reservas", "Plataforma E-learning",
    "Sistema Bancario", "Gestión Hospitalaria"
]

actores_base = [
    "Cliente", "Administrador", "Supervisor", "Analista", "Usuario"
]

casos_uso_base = [
    "Gestionar perfil", "Registrar usuario", "Autenticar usuario",
    "Realizar operación", "Consultar datos", "Generar reporte",
    "Configurar sistema", "Auditar actividad"
]

# ========================
#  LIMPIEZA DE TEXTO
# ========================
def limpiar(s):
    return re.sub(r"[^\w\s\-\.]", "", s)

# ========================
#  GENERAR DIAGRAMA
# ========================
def generar_diagrama(sistema, actores, casos):
    
    sistema = limpiar(sistema)

    d = f"""
@startuml
title {sistema}

left to right direction
skinparam packageStyle rectangle
skinparam usecase {{
    BackgroundColor #EEF7FF
    BorderColor #1A4A7A
}}
skinparam actor {{
    BackgroundColor White
    BorderColor Black
}}

"""

    # ======================
    # ACTORES
    # ======================
    actor_alias = {}
    for i, a in enumerate(actores):
        alias = f"A{i}"
        actor_alias[a] = alias
        d += f'actor "{limpiar(a)}" as {alias}\n'

    d += "\n"

    # ======================
    # CASOS DE USO AGRUPADOS
    # ======================
    caso_alias = {}
    random.shuffle(casos)

    # División en paquetes
    g1 = casos[:len(casos)//2]
    g2 = casos[len(casos)//2:]

    d += f'package "Módulo Principal" {{\n'
    for i, c in enumerate(g1):
        alias = f"U{i}"
        caso_alias[c] = alias
        d += f'  usecase "{limpiar(c)}" as {alias}\n'
    d += "}\n\n"

    d += f'package "Módulo Secundario" {{\n'
    for j, c in enumerate(g2, start=len(g1)):
        alias = f"U{j}"
        caso_alias[c] = alias
        d += f'  usecase "{limpiar(c)}" as {alias}\n'
    d += "}\n\n"

    # ======================
    # RELACIONES PRINCIPALES
    # ======================
    relaciones = set()

    for a in actores:
        cu = random.choice(casos)
        aliasA = actor_alias[a]
        aliasU = caso_alias[cu]
        d += f"{aliasA} --> {aliasU}\n"
        relaciones.add((aliasA, aliasU))

    d += "\n"

    # ======================
    # RELACIONES INCLUDE / EXTEND
    # ======================
    
    if len(casos) >= 4:
        base = casos[0]
        incl = casos[1]
        d += f"{caso_alias[base]} ..> {caso_alias[incl]} : <<include>>\n"

        ext = casos[2]
        d += f"{caso_alias[base]} ..> {caso_alias[ext]} : <<extend>>\n"

    d += "\n@enduml"
    return d

# ======================
# VALIDACIÓN BÁSICA
# ======================
def validar(codigo):
    definidos = set()
    refs = set()

    for line in codigo.splitlines():
        
        m = re.search(r' as (\w+)', line)
        if m:
            definidos.add(m.group(1))

        if "-->" in line or "..>" in line:
            ids = re.findall(r'\b[A-Za-z]\w*\b', line)
            for i in ids:
                if i not in ["include", "extend"]:
                    refs.add(i)

    return refs.issubset(definidos)

# ======================
# CODIFICADOR PLANTUML
# ======================
def plantuml_encode(text):
    compressed = zlib.compress(text.encode("utf-8"))
    encoded = base64.b64encode(compressed).decode("ascii")
    pu_alphabet = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
    b64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    return encoded.translate(str.maketrans(b64, pu_alphabet))

# ======================
# GENERAR DIAGRAMAS
# ======================
os.makedirs("diagramas", exist_ok=True)

for i in range(10):
    sistema = random.choice(sistemas)
    actores = random.sample(actores_base, 3)
    casos = random.sample(casos_uso_base, 6)

    for intento in range(3):
        codigo = generar_diagrama(sistema, actores, casos)
        if validar(codigo):
            break

    encoded = plantuml_encode(codigo)
    url = f"https://www.plantuml.com/plantuml/png/~1{encoded}"

    r = requests.get(url)
    if r.status_code == 200 and r.content.startswith(b"\x89PNG"):
        with open(f"diagramas/diagrama_{i+1:03d}.png", "wb") as f:
            f.write(r.content)
        print(f"OK {i+1}")
    else:
        with open(f"diagramas/diagrama_{i+1:03d}.txt", "w") as f:
            f.write(codigo)
        print(f"ERROR {i+1}")

    time.sleep(2)
