# Módulo de Préstamo de Activos (Odoo 18)
Módulo de Carga de Activos

Módulo sencillo de Odoo para gestionar el préstamo de activos a empleados.

Características:

- Modelo de Préstamo de Activos
- Estados: Borrador → En Préstamo → Devuelto
- Secuencia automática (LOAN/AAAA/0001)
- Firma del empleado
- Informe PDF del comprobante de entrega
- Seguimiento de Chatter
- Recordatorio de actividad para la devolución de activos

---

Requisitos

- Docker
- Docker Compose

---
Pasos para funcionamiento:
    Ejecutar el entorno
    Clonar el repositorio
    docker compose up -d
    iniciar Odoo registrando usuario
    activar asset loan