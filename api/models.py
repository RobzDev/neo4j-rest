

from neomodel import (StructuredNode, StringProperty, IntegerProperty,
                      UniqueIdProperty, RelationshipTo, RelationshipFrom,
                      StructuredRel)

# --- Modelo para las Relaciones con Propiedades ---
# Usaremos esta clase para definir la propiedad 'rating' en la relación RATED.
class RatedRelationship(StructuredRel):
    """
    Define la propiedad 'rating' que vive DENTRO de la relación
    entre un Usuario y una Película.
    """
    rating = IntegerProperty(required=True)


# --- Modelos para los Nodos (Nodos del Grafo) ---

class Genre(StructuredNode):
    """ Representa un nodo de Género de película (ej. 'Acción', 'Comedia'). """
    # UniqueIdProperty es un identificador único automático para cada nodo.
    # Es como el 'id' autoincremental en SQL.
    uid = UniqueIdProperty()
    # StringProperty es para guardar texto.
    # 'unique_index=True' asegura que no haya dos géneros con el mismo nombre.
    name = StringProperty(unique_index=True, required=True)


class Actor(StructuredNode):
    """ Representa un nodo de Actor. """
    uid = UniqueIdProperty()
    name = StringProperty(unique_index=True, required=True)
    
    # Define la relación INVERSA. Desde un Actor, podemos ver las películas
    # en las que actuó. 'RelationshipFrom' indica que la relación "viene"
    # desde la película hacia el actor.
    movies = RelationshipFrom('Movie', 'ACTED_IN')


class Movie(StructuredNode):
    """ Representa un nodo de Película. """
    uid = UniqueIdProperty()
    title = StringProperty(required=True)
    year = IntegerProperty() # IntegerProperty es para guardar números enteros.

    # --- Definición de Relaciones ---
    # Desde una Película, podemos llegar a los Actores a través de la relación 'ACTED_IN'.
    # Usamos strings ('Actor', 'Genre') para evitar errores de importación circular.
    actors = RelationshipTo('Actor', 'ACTED_IN')
    
    # Una película solo puede tener un género en este modelo simple.
    genre = RelationshipTo('Genre', 'BELONGS_TO')


class User(StructuredNode):
    """ Representa un nodo de Usuario. """
    uid = UniqueIdProperty()
    username = StringProperty(unique_index=True, required=True)
    
    # Esta es una relación especial. No solo conecta User con Movie,
    # sino que también guarda datos EN la relación misma (el rating).
    # Por eso usamos 'model=RatedRelationship'.
    rated_movies = RelationshipTo('Movie', 'RATED', model=RatedRelationship)
