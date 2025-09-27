"""
Модуль для управления изображениями: загрузка, переключение, масштабирование, сохранение.
"""

from PIL import Image, ImageTk
from pathlib import Path

class ImageManager:
    """Класс для управления изображениями приложения."""

    def __init__(self):
        """Инициализация менеджера изображений."""
        self.current_image = None
        self.original_image = None
        self.current_image_path = None
        self.image_cache = {}  # Кэш для загруженных изображений

        # Список заготовленных изображений (пути к файлам)
        self.default_images = self._get_default_images()
        self.current_image_index = 0

    def _get_default_images(self):
        """Получить список путей к заготовленным изображениям."""
        # Создаем папку с примерами изображений, если её нет
        sample_dir = Path("images")
        sample_dir.mkdir(exist_ok=True)

        # Создаем несколько тестовых изображения, если их нет
        sample_images = []
        for i in range(1, 6):
            img_path = sample_dir / f"sample_{i}.png"
            if not img_path.exists():
                # Создаем простое тестовое изображение
                self._create_sample_image(img_path, i)
            sample_images.append(str(img_path))

        return sample_images

    @staticmethod
    def _create_sample_image(path, index):
        """Создать тестовое изображение."""
        from PIL import ImageDraw
        img = Image.new('RGB', (480, 320), color=(50 * index, 240, 160))
        draw = ImageDraw.Draw(img)
        draw.text((50, 50), f"Пример {index}", fill=(255, 255, 255))
        img.save(path)

    def load_default_image(self):
        """Загрузить текущее изображение из списка заготовленных."""
        if not self.default_images:
            return None

        path = self.default_images[self.current_image_index]
        return self.load_image(path)

    def load_image(self, file_path):
        """Загрузить изображение из файла."""
        try:
            self.original_image = Image.open(file_path)
            self.current_image = self.original_image.copy()
            self.current_image_path = file_path
            return True
        except Exception as e:
            print(f"Ошибка загрузки изображения: {e}")
            return False

    def save_image(self, file_path, format=None):
        """
        Сохранить текущее изображение в файл.

        Args:
            file_path: путь для сохранения
            format: формат файла (если None, определяется из расширения)

        Returns:
            bool: успех операции
        """
        if self.current_image is None:
            return False

        try:
            # Определяем формат из расширения, если не указан явно
            if format is None:
                ext = Path(file_path).suffix.lower()
                format_map = {
                    '.jpg': 'JPEG',
                    '.jpeg': 'JPEG',
                    '.png': 'PNG',
                    '.bmp': 'BMP',
                    '.gif': 'GIF',
                    '.tiff': 'TIFF'
                }
                format = format_map.get(ext, 'PNG')

            # Сохраняем изображение
            self.current_image.save(file_path, format=format)
            return True
        except Exception as e:
            print(f"Ошибка сохранения изображения: {e}")
            return False

    def get_suggested_filename(self):
        """
        Получить предложенное имя файла для сохранения.

        Returns:
            str: предложенное имя файла
        """
        if self.current_image_path:
            original_path = Path(self.current_image_path)
            name = original_path.stem
            extension = original_path.suffix
            return f"{name}_edited{extension}"
        else:
            return "edited_image.png"

    def next_image(self):
        """Переключить на следующее изображение в карусели."""
        self.current_image_index = (self.current_image_index + 1) % len(self.default_images)
        return self.load_default_image()

    def get_image_for_display(self, width, height):
        """
        Получить изображение, масштабированное для отображения.

        Args:
            width: ширина области отображения
            height: высота области отображения

        Returns:
            ImageTk.PhotoImage: изображение для отображения в tkinter
        """
        if self.current_image is None:
            return None

        # Масштабируем изображение с сохранением пропорций
        img = self.current_image.copy()
        img.thumbnail((width, height), Image.Resampling.LANCZOS)

        return ImageTk.PhotoImage(img)

    def reset_to_original(self):
        """Сбросить изображение к оригиналу (убрать фильтры)."""
        if self.original_image:
            self.current_image = self.original_image.copy()
            return True
        return False

    def apply_filter(self, filter_func, *args):
        """
        Применить фильтр к текущему изображению.

        Args:
            filter_func: функция фильтра
            *args: аргументы для функции фильтра

        Returns:
            bool: успех операции
        """
        if self.current_image is None:
            return False

        try:
            self.current_image = filter_func(self.current_image, *args)
            return True
        except Exception as e:
            print(f"Ошибка применения фильтра: {e}")
            return False