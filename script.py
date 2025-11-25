import os
import random
import re
import zlib
import base64
import time
import requests

# ==========================================
# BASE DE DATOS AMPLIADA
# ==========================================

sistemas = [
    "Sistema de Gestión de Reservas", "Plataforma E-learning",
    "Sistema Bancario", "Gestión Hospitalaria", "Sistema de Logística",
    "Portal de Clientes", "Sistema de Inventarios",
    "Plataforma de Facturación", "Red Social Empresarial",
    "Sistema de Gestión Académica"
]

actores_base = [
    "Cliente", "Administrador", "Supervisor", "Analista", "Usuario",
    "Auditor", "Proveedor", "Sistema Externo", "API Interna",
    "Operador", "Gerente", "Técnico", "Agente de Soporte",
    "Módulo de Pagos", "Servicio de Correo", "Contador",
    "Recepcionista", "Estudiante", "Profesor"
]

casos_uso_base = [
    "Registrar usuario", "Autenticar usuario", "Gestionar perfil",
    "Configurar sistema", "Consultar datos", "Realizar operación",
    "Generar reporte", "Auditar actividad", "Enviar notificación",
    "Cargar documento", "Descargar archivo", "Exportar datos",
    "Importar datos", "Actualizar registro", "Eliminar elemento",
    "Validar información", "Asignar tarea", "Revisar estado",
    "Procesar solicitud", "Confirmar acción", "Notificar evento",
    "Gestionar permisos", "Crear entidad", "Modificar entidad",
    "Aprobar proceso", "Cancelar operación", "Buscar elementos",
    "Filtrar resultados", "Ver estadísticas", "Simular operación"
]

# Para include/extend
incl_ext_pool = [
    "Validar datos", "Confirmar operación", "Registrar evento",
    "Generar log", "Enviar alerta", "Comprobar disponibilidad",
    "Manejar error", "Autenticación fallida", "Verificar permisos"
]

# ========================
# LIMPIEZA DE TEXTO
# ========================
def limpiar(s):
    return re.sub(r"[^\w\s\-\.]", "", s)

# ========================
# GENERAR DIAGRAMA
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

    # División en 3 paquetes para diagramas más grandes
    tercio = len(casos) // 3
    g1 = casos[:tercio]
    g2 = casos[tercio:tercio*2]
    g3 = casos[tercio*2:]

    # Paquete 1
    d += f'package "Módulo Principal" {{\n'
    for i, c in enumerate(g1):
        alias = f"U{i}"
        caso_alias[c] = alias
        d += f'  usecase "{limpiar(c)}" as {alias}\n'
    d += "}\n\n"

    # Paquete 2
    d += f'package "Módulo Secundario" {{\n'
    for j, c in enumerate(g2, start=len(g1)):
        alias = f"U{j}"
        caso_alias[c] = alias
        d += f'  usecase "{limpiar(c)}" as {alias}\n'
    d += "}\n\n"

    # Paquete 3
    d += f'package "Módulo Complementario" {{\n'
    for k, c in enumerate(g3, start=len(g1) + len(g2)):
        alias = f"U{k}"
        caso_alias[c] = alias
        d += f'  usecase "{limpiar(c)}" as {alias}\n'
    d += "}\n\n"

    # ======================
    # RELACIONES MÚLTIPLES
    # ======================
    for a in actores:
        # entre 3 y 6 conexiones por actor → diagrama más grande
        for cu in random.sample(casos, random.randint(3, min(6, len(casos)))):
            d += f"{actor_alias[a]} --> {caso_alias[cu]}\n"

    d += "\n"

    # ======================
    # INCLUDE / EXTEND MÚLTIPLES
    # ======================
    for base in random.sample(casos, min(5, len(casos))):
        destino = random.choice(casos)
        if base != destino:
            d += f"{caso_alias[base]} ..> {caso_alias[destino]} : <<include>>\n"

    for base in random.sample(casos, min(5, len(casos))):
        destino = random.choice(casos)
        if base != destino:
            d += f"{caso_alias[base]} ..> {caso_alias[destino]} : <<extend>>\n"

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

NUM_DIAGRAMAS = 20  # puedes subir a 50, 100 o 200

for i in range(NUM_DIAGRAMAS):
    sistema = random.choice(sistemas)
    actores = random.sample(actores_base, random.randint(5, 10))
    casos = random.sample(casos_uso_base, random.randint(15, 30))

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

    time.sleep(1)

