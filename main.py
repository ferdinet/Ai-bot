# main.py
from kivymd.app import MDApp
from kivymd.uix.screen import MDScreen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.label import MDLabel
from kivymd.uix.toolbar import MDTopAppBar
from kivy.core.window import Window

# Настройки для теста на ПК (на телефоне это не нужно)
Window.size = (360, 640)

class CalculatorScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        # Главный макет
        main_layout = MDBoxLayout(orientation='vertical')
        
        # Шапка
        tbar = MDTopAppBar(title="Супер Калькулятор 13")
        main_layout.add_widget(tbar)
        
        # Контентная область с отступами
        content_layout = MDBoxLayout(orientation='vertical', padding="20dp", spacing="10dp")
        
        # --- СЕКЦИЯ 1: Обычный Плюс ---
        content_layout.add_widget(MDLabel(text="Простое сложение", halign="center", font_style="H6"))
        
        inputs_plus = MDBoxLayout(spacing="10dp", adaptive_height=True)
        self.in_plus1 = MDTextField(hint_text="Число А", input_filter='float')
        self.in_plus2 = MDTextField(hint_text="Число Б", input_filter='float')
        inputs_plus.add_widget(self.in_plus1)
        inputs_plus.add_widget(self.in_plus2)
        content_layout.add_widget(inputs_plus)
        
        btn_plus = MDRaisedButton(text="Сложить", pos_hint={"center_x": .5})
        btn_plus.bind(on_press=self.calc_plus)
        content_layout.add_widget(btn_plus)
        
        self.lbl_plus_res = MDLabel(text="Результат: 0", halign="center", theme_text_color="Secondary")
        content_layout.add_widget(self.lbl_plus_res)
        
        content_layout.add_widget(MDLabel(text="---", halign="center"))

        # --- СЕКЦИЯ 2: Комиссия Steam (15%) ---
        content_layout.add_widget(MDLabel(text="Комиссия Steam (15%)", halign="center", font_style="H6"))
        self.in_steam = MDTextField(hint_text="Цена продажи на ТП", input_filter='float')
        content_layout.add_widget(self.in_steam)
        
        btn_steam = MDRaisedButton(text="Считать чистыми", pos_hint={"center_x": .5}, md_bg_color="green")
        btn_steam.bind(on_press=self.calc_steam)
        content_layout.add_widget(btn_steam)
        
        self.lbl_steam_res = MDLabel(text="Ты получишь: 0", halign="center", theme_text_color="Success")
        content_layout.add_widget(self.lbl_steam_res)

        # Добавляем все в главный макет
        main_layout.add_widget(content_layout)
        # Распорка, чтобы все было вверху
        main_layout.add_widget(MDBoxLayout()) 
        
        self.add_widget(main_layout)

    # ЛОГИКА
    def calc_plus(self, instance):
        try:
            a = float(self.in_plus1.text) if self.in_plus1.text else 0
            b = float(self.in_plus2.text) if self.in_plus2.text else 0
            res = a + b
            self.lbl_plus_res.text = f"Результат: {res}"
            self.lbl_plus_res.theme_text_color = "Primary"
        except ValueError:
            self.lbl_plus_res.text = "Ошибка ввода!"
            self.lbl_plus_res.theme_text_color = "Error"

    def calc_steam(self, instance):
        try:
            price = float(self.in_steam.text) if self.in_steam.text else 0
            # Комиссия Steam 15% (цена / 1.15)
            pure_price = round(price / 1.15, 2)
            self.lbl_steam_res.text = f"Ты получишь: {pure_price}"
        except ValueError:
            self.lbl_steam_res.text = "Ошибка ввода!"

class SuperCalcApp(MDApp):
    def build(self):
        self.theme_cls.primary_palette = "Teal"  # Основной цвет
        self.theme_cls.theme_style = "Dark"      # Темная тема
        return CalculatorScreen()

if __name__ == '__main__':
    SuperCalcApp().run()