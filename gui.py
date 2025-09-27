"""
Модуль графического интерфейса приложения.
Содержит все виджеты и их расположение.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

class ImageEditorGUI:
    """Класс для создания и управления графическим интерфейсом."""

    def __init__(self, root, app):
        """
        Инициализация графического интерфейса.

        Args:
            root: главное окно tkinter
            app: экземпляр основного класса приложения
        """
        self.root = root
        self.app = app
        self.current_photo_image = None  # Для предотвращения сборки мусора

        self.setup_ui()
        self.load_initial_image()

    def setup_ui(self):
        """Настройка пользовательского интерфейса."""
        self.setup_styles()
        self.create_main_frames()
        self.create_image_frame()
        self.create_control_frame()
        self.bind_events()

    @staticmethod
    def setup_styles():
        """Настройка стилей виджетов."""
        style = ttk.Style()
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TButton', padding=6)
        style.configure('Title.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Save.TButton', background='#4CAF50', foreground='white')

    def create_main_frames(self):
        """Создание основных рамок интерфейса."""
        # Главная рамка
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Рамка для изображения и управления
        self.content_frame = ttk.Frame(self.main_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True)

        # Рамка для изображения (слева)
        self.image_frame = ttk.LabelFrame(self.content_frame, text="Изображение", padding="10")
        self.image_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Рамка для управления (справа)
        self.control_frame = ttk.LabelFrame(self.content_frame, text="Управление", width=250)
        self.control_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))
        self.control_frame.pack_propagate(False)

    def create_image_frame(self):
        """Создание области для отображения изображения."""
        # Canvas для отображения изображения
        self.canvas = tk.Canvas(self.image_frame, bg='white', relief=tk.SUNKEN, bd=1)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Метка для отображения информации об изображении
        self.image_info_label = ttk.Label(self.image_frame, text="Изображение не загружено")
        self.image_info_label.pack(pady=5)

    def create_control_frame(self):
        """Создание панели управления."""
        # Кнопки управления изображениями
        img_control_frame = ttk.LabelFrame(self.control_frame, text="Управление изображениями")
        img_control_frame.pack(fill=tk.X, padx=5, pady=5)

        self.next_image_btn = ttk.Button(
            img_control_frame,
            text="Сменить изображение",
            command=self.next_image
        )
        self.next_image_btn.pack(fill=tk.X, pady=2)

        self.load_image_btn = ttk.Button(
            img_control_frame,
            text="Загрузить своё",
            command=self.load_custom_image
        )
        self.load_image_btn.pack(fill=tk.X, pady=2)

        # Кнопки фильтров
        filters_frame = ttk.LabelFrame(self.control_frame, text="Фильтры")
        filters_frame.pack(fill=tk.X, padx=5, pady=5)

        self.invert_btn = ttk.Button(
            filters_frame,
            text="Инверсия",
            command=lambda: self.apply_filter(self.app.filters.invert)
        )
        self.invert_btn.pack(fill=tk.X, pady=2)

        self.grayscale_btn = ttk.Button(
            filters_frame,
            text="Черно-белый",
            command=lambda: self.apply_filter(self.app.filters.grayscale)
        )
        self.grayscale_btn.pack(fill=tk.X, pady=2)

        self.blur_btn = ttk.Button(
            filters_frame,
            text="Размытие",
            command=lambda: self.apply_filter(self.app.filters.blur)
        )
        self.blur_btn.pack(fill=tk.X, pady=2)

        self.sharpen_btn = ttk.Button(
            filters_frame,
            text="Резкость",
            command=lambda: self.apply_filter(self.app.filters.sharpen)
        )
        self.sharpen_btn.pack(fill=tk.X, pady=2)

        # Кнопка сохранения (выделенная цветом)
        self.save_btn = ttk.Button(
            self.control_frame,
            text="💾 Сохранить изображение",
            command=self.save_image,
            style='Save.TButton' if 'Save.TButton' in ttk.Style().theme_names() else 'TButton'
        )
        self.save_btn.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=(5, 10))

        # Кнопка сброса
        self.reset_btn = ttk.Button(
            self.control_frame,
            text="Сбросить фильтры",
            command=self.reset_filters
        )
        self.reset_btn.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=5)

    def bind_events(self):
        """Привязка обработчиков событий."""
        self.root.bind('<Configure>', self.on_window_resize)
        self.canvas.bind('<Configure>', self.on_canvas_resize)

    def load_initial_image(self):
        """Загрузка начального изображения при запуске."""
        if self.app.image_manager.load_default_image():
            self.update_image_display()

    def update_image_display(self):
        """Обновить отображение изображения на canvas."""
        if not self.app.image_manager.current_image:
            return

        # Получаем размеры canvas
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()

        if canvas_width <= 1 or canvas_height <= 1:
            return

        # Получаем масштабированное изображение
        self.current_photo_image = self.app.image_manager.get_image_for_display(
            canvas_width - 10, canvas_height - 10
        )

        if self.current_photo_image:
            # Очищаем canvas и отображаем изображение по центру
            self.canvas.delete("all")

            # Центрируем изображение
            x = canvas_width // 2
            y = canvas_height // 2

            self.canvas.create_image(x, y, image=self.current_photo_image, anchor=tk.CENTER)

            # Обновляем информацию об изображении
            img = self.app.image_manager.current_image
            info_text = f"Размер: {img.width}×{img.height} | Формат: {img.format or 'N/A'}"
            self.image_info_label.config(text=info_text)

    def next_image(self):
        """Обработчик кнопки 'Сменить изображение'."""
        if self.app.image_manager.next_image():
            self.update_image_display()

    def load_custom_image(self):
        """Обработчик кнопки 'Загрузить своё'."""
        file_path = filedialog.askopenfilename(
            title="Выберите изображение",
            filetypes=[
                ("Изображения", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff"),
                ("Все файлы", "*.*")
            ]
        )

        if file_path and self.app.image_manager.load_image(file_path):
            self.update_image_display()
        elif file_path:
            messagebox.showerror("Ошибка", "Не удалось загрузить изображение!")

    def save_image(self):
        """Обработчик кнопки 'Сохранить изображение'."""
        if self.app.image_manager.current_image is None:
            messagebox.showwarning("Предупреждение", "Нет изображения для сохранения!")
            return

        # Предлагаем имя файла по умолчанию
        suggested_name = self.app.image_manager.get_suggested_filename()

        file_path = filedialog.asksaveasfilename(
            title="Сохранить изображение",
            initialfile=suggested_name,
            defaultextension=".png",
            filetypes=[
                ("PNG изображения", "*.png"),
                ("JPEG изображения", "*.jpg"),
                ("Все файлы", "*.*")
            ]
        )

        if file_path:
            try:
                if self.app.image_manager.save_image(file_path):
                    messagebox.showinfo("Успех", f"Изображение успешно сохранено!\n{file_path}")
                else:
                    messagebox.showerror("Ошибка", "Не удалось сохранить изображение!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка при сохранении: {str(e)}")

    def apply_filter(self, filter_func):
        """Применить выбранный фильтр к изображению."""
        if self.app.image_manager.apply_filter(filter_func):
            self.update_image_display()
        else:
            messagebox.showerror("Ошибка", "Не удалось применить фильтр!")

    def reset_filters(self):
        """Сбросить все примененные фильтры."""
        if self.app.image_manager.reset_to_original():
            self.update_image_display()

    def on_window_resize(self, _):
        """Обработчик изменения размера окна."""
        self.update_image_display()

    def on_canvas_resize(self, _):
        """Обработчик изменения размера canvas."""
        self.update_image_display()