import os
from django.core.exceptions import ValidationError


def validate_image(value):
    max_size = 2 * 1024 * 1024
    ext = os.path.splitext(value.name)[1].lower()

    if value.size > max_size:
        raise ValidationError('Image too large')

    if ext not in ['.jpg', '.jpeg', '.png']:
        raise ValidationError('Invalid image format')


def validate_file(value):
    max_size = 5 * 1024 * 1024
    ext = os.path.splitext(value.name)[1].lower()

    if value.size > max_size:
        raise ValidationError('File too large')

    if ext not in ['.pdf', '.txt']:
        raise ValidationError('Invalid file format')