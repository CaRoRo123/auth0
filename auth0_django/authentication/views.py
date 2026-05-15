import json
import os
from urllib.parse import urlencode, quote_plus

import requests
from authlib.integrations.django_client import OAuth
from django.conf import settings
from django.shortcuts import redirect, render
from django.urls import reverse

# ── OAuth client ──────────────────────────────────────────────────────────────
oauth = OAuth()
oauth.register(
    "auth0",
    client_id=settings.AUTH0_CLIENT_ID,
    client_secret=settings.AUTH0_CLIENT_SECRET,
    client_kwargs={"scope": "openid profile email"},
    server_metadata_url=(
        f"https://{settings.AUTH0_DOMAIN}/.well-known/openid-configuration"
    ),
)


# ── Vistas ────────────────────────────────────────────────────────────────────

def index(request):
    """Página principal: muestra datos del usuario si está autenticado."""
    user = request.session.get("user")
    return render(request, "authentication/index.html", {"user": user})


def login(request):
    """Redirige al usuario a la página de login de Auth0."""
    callback_url = request.build_absolute_uri(reverse("callback"))
    return oauth.auth0.authorize_redirect(request, callback_url)


def callback(request):
    """Auth0 llama a esta URL después del login exitoso."""
    token = oauth.auth0.authorize_access_token(request)
    # El id_token ya viene decodificado en token["userinfo"] gracias a openid
    request.session["user"] = token["userinfo"]
    return redirect(reverse("index"))


def logout(request):
    """Cierra la sesión local y redirige al logout de Auth0."""
    request.session.clear()

    return_to = request.build_absolute_uri(reverse("index"))
    logout_url = (
        f"https://{settings.AUTH0_DOMAIN}/v2/logout?"
        + urlencode(
            {"returnTo": return_to, "client_id": settings.AUTH0_CLIENT_ID},
            quote_via=quote_plus,
        )
    )
    return redirect(logout_url)
