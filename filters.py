"""
Модуль с функциями применения фильтров к изображениям.
"""

from PIL import Image, ImageFilter


class ImageFilters:
    """Класс, содержащий методы для применения фильтров к изображениям."""

    @staticmethod
    def invert(image):
        """
        Инвертировать цвета изображения.

        Args:
            image: PIL Image объект

        Returns:
            PIL Image: изображение с инвертированными цветами
        """
        if image.mode == 'RGBA':
            # Для изображений с прозрачностью
            r, g, b, a = image.split()
            rgb_image = Image.merge('RGB', (r, g, b))
            inverted = ImageOps.invert(rgb_image)
            r, g, b = inverted.split()
            return Image.merge('RGBA', (r, g, b, a))
        else:
            return ImageOps.invert(image)

    @staticmethod
    def grayscale(image):
        """
        Преобразовать изображение в оттенки серого.

        Args:
            image: PIL Image объект

        Returns:
            PIL Image: черно-белое изображение
        """
        return image.convert('L').convert('RGB')

    @staticmethod
    def blur(image, radius=2):
        """
        Применить размытие к изображению.

        Args:
            image: PIL Image объект
            radius: радиус размытия (по умолчанию 2)

        Returns:
            PIL Image: размытое изображение
        """
        return image.filter(ImageFilter.GaussianBlur(radius))

    @staticmethod
    def sharpen(image):
        """
        Увеличить резкость изображения.

        Args:
            image: PIL Image объект

        Returns:
            PIL Image: изображение с увеличенной резкостью
        """
        return image.filter(ImageFilter.SHARPEN)


# Для обратной совместимости
from PIL import ImageOps


def apply_invert(image):
    """Функция-обертка для инверсии."""
    return ImageFilters.invert(image)


def apply_grayscale(image):
    """Функция-обертка для grayscale."""
    return ImageFilters.grayscale(image)


def apply_blur(image):
    """Функция-обертка для размытия."""
    return ImageFilters.blur(image)