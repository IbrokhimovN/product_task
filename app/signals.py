from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Product
from .documents import ProductDocument


@receiver(post_save, sender=Product)
def update_document_on_save(sender, instance, **kwargs):
    ProductDocument().update(instance)


@receiver(post_delete, sender=Product)
def delete_document_on_delete(sender, instance, **kwargs):
    try:
        ProductDocument().delete(instance)
    except Exception:
        pass
