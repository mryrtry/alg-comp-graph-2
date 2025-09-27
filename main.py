"""
Основной модуль приложения для обработки изображений.
Создает главное окно и связывает все компоненты приложения.
"""

import tkinter as tk
from gui import ImageEditorGUI
from image_manager import ImageManager
from filters import ImageFilters


class ImageEditorApp:
    """Основной класс приложения, управляющий всеми компонентами."""

    def __init__(self):
        """Инициализация главного окна и компонентов приложения."""
        self.root = tk.Tk()
        self.root.title("Редактор изображений")
        self.root.geometry("800x600")
        self.root.minsize(700, 500)

        # Инициализация компонентов
        self.image_manager = ImageManager()
        self.filters = ImageFilters()
        self.gui = ImageEditorGUI(self.root, self)

    def run(self):
        """Запуск главного цикла приложения."""
        self.root.mainloop()


def main():
    """Точка входа в приложение."""
    app = ImageEditorApp()
    app.run()


if __name__ == "__main__":
    main()