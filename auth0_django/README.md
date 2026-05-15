# Auth0 + Django — Login/Logout básico

Proyecto Django mínimo con autenticación Auth0 usando sesiones web.

---

## Estructura

```
auth0_django/
├── auth0_django/          # Configuración del proyecto Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── authentication/        # App con la lógica de Auth0
│   ├── views.py           # login, callback, logout, index
│   ├── urls.py
│   └── templates/
│       └── authentication/
│           └── index.html
├── manage.py
├── requirements.txt
└── .env.example
```

## Flujo de autenticación

```
Usuario → /login/ → Auth0 Universal Login → /callback/ → Sesión guardada → /
                                                                            ↓
Usuario ← /       ← sesión borrada       ← Auth0 logout ← /logout/ ← click
```

---

## Configuración en Auth0

1. Entra a [manage.auth0.com](https://manage.auth0.com) y crea una aplicación.
2. Tipo: **Regular Web Application**.
3. En **Settings** configura:
   - **Allowed Callback URLs**: `http://localhost:8000/callback`
   - **Allowed Logout URLs**: `http://localhost:8000`
4. Copia el **Domain**, **Client ID** y **Client Secret**.

---

## Instalación y ejecución

```bash
# 1. Clonar / descomprimir el proyecto
cd auth0_django

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Crear el archivo .env (a partir del ejemplo)
cp .env.example .env
# Edita .env con tus credenciales de Auth0

# 5. Migrar base de datos (para sesiones)
python manage.py migrate

# 6. Correr el servidor
python manage.py runserver
```

Abre `http://localhost:8000` en tu navegador.

---

## Variables de entorno (.env)

| Variable              | Descripción                                      |
|-----------------------|--------------------------------------------------|
| `AUTH0_CLIENT_ID`     | Client ID de tu app en Auth0                     |
| `AUTH0_CLIENT_SECRET` | Client Secret de tu app en Auth0                 |
| `AUTH0_DOMAIN`        | Ej: `dev-xxxx.us.auth0.com`                      |
| `AUTH0_CALLBACK_URL`  | `http://localhost:8000/callback`                 |
| `DJANGO_SECRET_KEY`   | Clave secreta de Django (cambia en producción)   |
| `DEBUG`               | `True` en desarrollo, `False` en producción      |

---

## Endpoints

| URL          | Descripción                                  |
|--------------|----------------------------------------------|
| `/`          | Página principal (muestra info del usuario)  |
| `/login/`    | Redirige a Auth0 para autenticarse           |
| `/callback/` | Auth0 regresa aquí tras el login             |
| `/logout/`   | Cierra sesión local y en Auth0               |
