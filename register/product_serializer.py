from import_export import resources
from .models import Classeur1  # Import from one level up

class ProductResource(resources.ModelResource):
    class Meta:
        model = Classeur1
        fields = '__all__'  # Include all fields for export (optional)
