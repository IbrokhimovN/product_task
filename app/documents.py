from django_elasticsearch_dsl import Document, Index, fields
from django_elasticsearch_dsl.registries import registry
from .models import Product, Category

PRODUCT_INDEX = Index('products')
PRODUCT_INDEX.settings(
    number_of_shards=1,
    number_of_replicas=0
)

@registry.register_document
class ProductDocument(Document):
    category_title = fields.TextField(attr="category.title")
    category_description = fields.TextField(attr="category.description")

    class Index:
        
        name = "products"

    class Django:
        model = Product
       
        fields = [
            "title",
            "description",
            "price",
            "created_at",
            
        ]
        related_models = [Category]

    def get_queryset(self):
        return super().get_queryset().select_related("category")

    def get_instances_from_related(self, related_instance):
        if isinstance(related_instance, Category):
            return related_instance.products.all()
