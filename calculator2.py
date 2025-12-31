from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class Calculator(GridLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.cols = 4  # 4 columns layout

        # Display
        self.display = TextInput(
            multiline=False,
            readonly=True,
            halign="right",
            font_size=32
        )
        self.add_widget(self.display)
        # Span display across all columns
        self.add_widget(Button(text="", disabled=True))
        self.add_widget(Button(text="", disabled=True))
        self.add_widget(Button(text="", disabled=True))

        # Buttons
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', '=', '+'
        ]

        for label in buttons:
            button = Button(
                text=label,
                font_size=28,
                on_press=self.on_button_press
            )
            self.add_widget(button)

    def on_button_press(self, instance):
        text = instance.text

        if text == "=":
            try:
                self.display.text = str(eval(self.display.text))
            except Exception:
                self.display.text = "Error"
        else:
            if self.display.text == "Error":
                self.display.text = ""
            self.display.text += text


class CalculatorApp(App):
    def build(self):
        return Calculator()


if __name__ == "__main__":
    CalculatorApp().run()
