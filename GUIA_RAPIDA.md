# Guía Rápida de Inicio - Hackathon: Survive the Outbreak API

## Resumen

Este proyecto es una API REST desarrollada con Django y Django REST Framework para un juego de supervivencia. Permite crear usuarios, ejecutar acciones, gestionar recursos y competir en un ranking global.

## Inicio Rápido en 5 Pasos

### Paso 1: Activar el Entorno Virtual

```bash
# En Windows:
cd Proyecto-Final
.\venv\Scripts\activate

# En macOS/Linux:
cd Proyecto-Final
source venv/bin/activate
```

### Paso 2: Verificar Dependencias

```bash
pip install django djangorestframework
```

### Paso 3: Aplicar Migraciones

```bash
python manage.py migrate
python manage.py load_acciones
```

### Paso 4: Crear Superusuario (Opcional)

```bash
python manage.py createsuperuser
```

### Paso 5: Iniciar el Servidor

```bash
python manage.py runserver
```

## Acceso a la API

- **API REST**: http://127.0.0.1:8000/api/
- **Panel Admin**: http://127.0.0.1:8000/admin/

## Primeras Acciones

### 1. Crear un Usuario

```bash
curl -X POST http://127.0.0.1:8000/api/usuarios/ \
  -H "Content-Type: application/json" \
  -d '{"username": "jugador1", "password": "seguro123"}'
```

### 2. Listar Acciones Disponibles

```bash
curl http://127.0.0.1:8000/api/acciones/
```

### 3. Ejecutar una Acción

```bash
curl -X POST http://127.0.0.1:8000/api/estados/1/ejecutar_accion/ \
  -H "Content-Type: application/json" \
  -d '{"accion_id": 1}'
```

### 4. Ver Ranking

```bash
curl http://127.0.0.1:8000/api/estados/ranking/
```

## Archivos Importantes

- `manage.py` - Script de gestión de Django
- `game/models.py` - Definición de modelos (Usuario, Acción, EstadoJugador)
- `game/views.py` - Lógica de endpoints
- `game/serializers.py` - Conversión de datos
- `game/urls.py` - Rutas de la aplicación
- `survival_api/settings.py` - Configuración del proyecto
- `survival_api/urls.py` - Rutas principales

## Estructura de Datos

**Usuario**: Contiene username y password
**Acción**: Acciones disponibles en el juego
**EstadoJugador**: Vida, energía, recursos y días sobrevividos

## Tipos de Acciones

1. **Búsqueda**: Aumenta recursos
2. **Descanso**: Aumenta energía
3. **Combate**: Disminuye vida
4. **General**: Disminuye energía

## Condiciones de Término

El jugador muere cuando:
- Vida ≤ 0
- Energía ≤ 0

## Bonificaciones Incluidas

✅ Código completamente comentado
✅ Pruebas unitarias
✅ Panel de administración
✅ Comando para cargar datos
✅ Validaciones en endpoints
✅ Relaciones correctas entre tablas

## Solución de Problemas

### Puerto en uso
```bash
python manage.py runserver 8001
```

### Base de datos corrupta
```bash
del db.sqlite3
python manage.py migrate
python manage.py load_acciones
```

### Ver migraciones pendientes
```bash
python manage.py showmigrations
```

## Ejecutar Pruebas

```bash
python manage.py test game.tests
```

## Notas Finales

- La API retorna JSON en todos los endpoints
- Las contraseñas se guardan sin encripción (solo para desarrollo)
- El componente aleatorio en las acciones oscila entre 0.5x y 1.5x el impacto base
- El estado se actualiza automáticamente tras cada acción

¡Que comience la supervivencia!
