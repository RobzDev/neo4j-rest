# en tu_app/serializers.py

from rest_framework import serializers
from .models import Movie, Actor, Genre, User

# --- Serializers para los Nodos Simples ---

class ActorSerializer(serializers.Serializer):
    """ Serializer para el modelo Actor. """
    uid = serializers.UUIDField(read_only=True)
    name = serializers.CharField(max_length=100)

class GenreSerializer(serializers.Serializer):
    """ Serializer para el modelo Genre. """
    uid = serializers.UUIDField(read_only=True)
    name = serializers.CharField(max_length=100)

class UserSerializer(serializers.Serializer):
    """ Serializer para el modelo User. """
    uid = serializers.UUIDField(read_only=True)
    username = serializers.CharField(max_length=100)


# --- Serializer Principal para Movie (con Relaciones) ---

class MovieSerializer(serializers.Serializer):
    """
    Traduce objetos Movie a JSON. Ahora también incluye las relaciones
    con actores y género.
    """
    uid = serializers.UUIDField(read_only=True)
    title = serializers.CharField(max_length=100, required=True)
    year = serializers.IntegerField(required=True)

    # Para MOSTRAR las relaciones, usamos serializers anidados de solo lectura.
    # Cuando pidas una película, verás la información completa de su género y actores.
    genre = GenreSerializer(read_only=True)
    actors = ActorSerializer(many=True, read_only=True)

    # Para CREAR/ACTUALIZAR una película, no enviaremos el objeto completo del género o actor,
    # sino solamente sus IDs (uid). 'write_only=True' significa que estos campos
    # solo se usarán al recibir datos (POST/PUT), pero no se mostrarán en la respuesta GET.
    genre_uid = serializers.UUIDField(write_only=True, required=False)
    actor_uids = serializers.ListField(
        child=serializers.UUIDField(), write_only=True, required=False
    )

# --- Serializer para el Desafío (Calificar Película) ---

class RatingSerializer(serializers.Serializer):
    """
    Este serializer se usa exclusivamente para el endpoint de calificar una película.
    Valida los datos necesarios para crear la relación RATED.
    """
    # El ID del usuario que está calificando.
    user_uid = serializers.UUIDField(required=True)
    # La calificación, un número del 1 al 5.
    rating = serializers.IntegerField(min_value=1, max_value=5, required=True)