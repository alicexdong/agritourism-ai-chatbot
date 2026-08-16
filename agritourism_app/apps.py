from django.apps import AppConfig
from .utils import load_model_and_tokenizer

class AgritourismAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'agritourism_app'

    def ready(self):
        # Load the model and tokenizer at app startup
        global tokenizer, model
        model_path = "/Users/alicedong/Documents/djangoai/agritourism_toolkit/agritourism_app/models/fine_tuned_bert"
        tokenizer, model = load_model_and_tokenizer(model_path)
