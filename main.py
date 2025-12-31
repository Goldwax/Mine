from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class RootWidget(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # vertical layout
        self.orientation = 'vertical'
        # the label that shows messages
        self.msg = Label(text="Tap the button below", font_size=28)
        # the button the user taps
        btn = Button(text="Tap me", size_hint=(1, 0.25), font_size=24)
        # bind the button press to a method
        btn.bind(on_press=self.on_button_press)

        # add widgets to layout
        self.add_widget(self.msg)
        self.add_widget(btn)

    def on_button_press(self, instance):
        # This runs when the button is pressed
        self.msg.text = "Hello, Michael! You tapped the button."

class MyApp(App):
    def build(self):
        return RootWidget()

if __name__ == "__main__":
    MyApp().run()
