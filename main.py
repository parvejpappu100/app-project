import kivy
kivy.require('2.0.0')

from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.lang import Builder

Builder.load_file("gpa_calculator.kv")

class GPACalculatorGrid(GridLayout):
    def __init__(self, **kwargs):
        super(GPACalculatorGrid, self).__init__(**kwargs)
        self.cols = 2
        self.spacing = 10
        self.padding = 20
        self.course_labels = []
        self.grade_inputs = []

        # Semester weights
        semester_info = [
            ("1st Semester", 0.10),
            ("2nd Semester", 0.10),
            ("3rd Semester", 0.10),
            ("4th Semester", 0.15),
            ("5th Semester", 0.20),
            ("6th Semester", 0.20),
            ("7th Semester", 0.20),
            ("8th Semester", 0.15)
        ]

        for name, weight in semester_info:
            course_label = Label(
    text=f"{name} ({int(weight*100)}%)",
    color=(0.2, 0.2, 0.2, 1),  # darker gray
    font_size="16sp",
    halign="left",
    valign="middle",
    text_size=(200, None),
    size_hint_y=None,
    height=40
)
            self.course_labels.append(course_label)
            self.add_widget(course_label)

            course_grade = TextInput(
    multiline=False,
    hint_text="Enter GPA",
    size_hint_y=None,
    height=40,
    input_filter='float',
    background_color=(1, 1, 1, 1),
    foreground_color=(0, 0, 0, 1),
    cursor_color=(0, 0.4, 0.7, 1)
)
            self.grade_inputs.append(course_grade)
            self.add_widget(course_grade)

        self.semester_info = semester_info

    def calculate_gpa(self, instance):
        weighted_sum = 0
        total_weight = 0

        for i, (name, weight) in enumerate(self.semester_info):
            try:
                grade = float(self.grade_inputs[i].text)
                if grade < 0 or grade > 4.0:
                    self.ids.gpa_label.text = "⚠ Invalid GPA (0.0 - 4.0)"
                    return
                weighted_sum += grade * weight
                total_weight += weight
            except ValueError:
                continue

        if total_weight == 0:
            self.ids.gpa_label.text = "⚠ Please enter at least one GPA"
            return

        gpa = weighted_sum / total_weight
        self.ids.gpa_label.text = f"🎓 Final GPA: {gpa:.2f}"

class GPACalculatorApp(App):
    def build(self):
        return GPACalculatorGrid()

if __name__ == '__main__':
    GPACalculatorApp().run()
