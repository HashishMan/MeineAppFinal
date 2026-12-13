from kivy.app import App
from kivy.uix.label import Label

class MeineApp(App):
    def build(self):
        return Label(text="Hallo Boss! Das ist meine erste App!")

MeineApp().run()
