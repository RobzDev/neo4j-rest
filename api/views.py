from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Movie
from .serializers import MovieSerializer

class MovieListView(APIView):
    """
    Gestiona las peticiones para listar todas las películas (GET)
    y para crear una nueva película (POST).
    """

    def get(self, request):
        """
        Devuelve la lista de todas las películas en la base de datos.
        """
        # 1. Obtener todos los nodos de tipo Movie.
        movies = Movie.nodes.all()
        # 2. Usar el serializer para traducirlos a JSON.
        #    'many=True' indica que estamos serializando una lista de objetos.
        serializer = MovieSerializer(movies, many=True)
        # 3. Devolver la respuesta.
        return Response(serializer.data)

    def post(self, request):
        """
        Crea un nuevo nodo de Película con los datos recibidos.
        """
        # 1. Tomar los datos JSON de la petición y dárselos al serializer.
        serializer = MovieSerializer(data=request.data)

        # 2. Validar los datos. ¿Nos dieron un título y un año?
        if serializer.is_valid():
            # 3. Si son válidos, crear la película y guardarla en Neo4j.
            movie = Movie(
                title=serializer.validated_data['title'],
                year=serializer.validated_data['year']
            ).save()
            
            # 4. Preparar la respuesta JSON del objeto que acabamos de crear.
            response_serializer = MovieSerializer(movie)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        
        # 5. Si los datos no son válidos, devolver un error.
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)