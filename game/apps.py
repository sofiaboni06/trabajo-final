from django.apps import AppConfig


class GameConfig(AppConfig):
    # Este atributo especifica el nombre del modelo predeterminado para esta aplicación
    default_auto_field = 'django.db.models.BigAutoField'
    # Este atributo especifica el nombre de la aplicación
    name = 'game'

    def ready(self):
        """
        Este método se ejecuta cuando la aplicación está lista.
        Se importan las señales para que se registren automáticamente.
        """
        # Se importan las señales para que Django las registre y se ejecuten en los momentos apropiados
        import game.signals
