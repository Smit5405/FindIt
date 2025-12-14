from django import template

register = template.Library()

@register.filter
def get_value(dictionary, key):
    """Fetch value from dictionary using a dynamic key."""
    return dictionary.get(key,"Key not found")