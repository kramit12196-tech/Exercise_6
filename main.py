from PySide6.QtWidgets import QApplication, QWidget, QFrame
from PySide6.QtWidgets import QLabel, QPushButton
from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

from About import AboutWindow

import numpy as np

# הגדרת החלון הראשי
class DiceWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.initUI()

    # הגדרת ממשק המשתמש
    def initUI(self):
        self.setWindowTitle("Dice Roll Simulation")
        self.resize(900, 550)

        # יצירת מערך לספירת ההופעות של כל סכום מ-2 עד 12
        self.sum_counts = np.zeros(11, dtype=int)
        self.x_values = np.arange(2, 13)

        # יצירת רכיבי הקוביות
        self.dice1_label = QLabel()
        self.dice2_label = QLabel()
        self.dice1_title_label = QLabel("Dice 1")
        self.dice2_title_label = QLabel("Dice 2")

        # יצירת רכיבי הסכום הנוכחי
        self.sum_title_label = QLabel("Current sum")
        self.sum_label = QLabel("-")

        # יצירת הכפתורים
        self.roll_button = QPushButton("Roll Dice")
        self.roll_10_button = QPushButton("×10")
        self.roll_20_button = QPushButton("×20")
        self.roll_50_button = QPushButton("×50")
        self.roll_100_button = QPushButton("×100")
        self.reset_button = QPushButton("Reset")
        self.about_button = QPushButton("About")

        # קו הפרדה בין הכפתורים לנתונים
        self.divider = QFrame()
        self.divider.setFrameShape(QFrame.HLine)

        # יצירת רכיבי הנתונים
        self.total_rolls_title_label = QLabel("Total rolls")
        self.total_rolls_label = QLabel("0")
        self.average_title_label = QLabel("Average sum")
        self.average_label = QLabel("-")

        # יצירת מסגרת וגרף מוטמע של Matplotlib
        self.graph_frame = QFrame()
        self.fig = Figure()
        self.canvas = FigureCanvasQTAgg(self.fig)
        self.ax = self.fig.add_subplot(111)

        # הגדרת שמות לרכיבים עבור קובץ העיצוב העתידי
        self.graph_frame.setObjectName("graph_frame")
        self.dice1_title_label.setObjectName("dice_title")
        self.dice2_title_label.setObjectName("dice_title")
        self.sum_title_label.setObjectName("sum_title")
        self.sum_label.setObjectName("sum_value")
        self.roll_button.setObjectName("roll_button")
        self.roll_10_button.setObjectName("multi_roll_button")
        self.roll_20_button.setObjectName("multi_roll_button")
        self.roll_50_button.setObjectName("multi_roll_button")
        self.roll_100_button.setObjectName("multi_roll_button")
        self.reset_button.setObjectName("reset_button")
        self.about_button.setObjectName("about_button")
        self.divider.setObjectName("divider")
        self.total_rolls_title_label.setObjectName("stat_title")
        self.average_title_label.setObjectName("stat_title")
        self.total_rolls_label.setObjectName("stat_value")
        self.average_label.setObjectName("stat_value")

        # יישור טקסט ותמונות למרכז
        self.dice1_label.setAlignment(Qt.AlignCenter)
        self.dice2_label.setAlignment(Qt.AlignCenter)
        self.dice1_title_label.setAlignment(Qt.AlignCenter)
        self.dice2_title_label.setAlignment(Qt.AlignCenter)
        self.sum_title_label.setAlignment(Qt.AlignCenter)
        self.sum_label.setAlignment(Qt.AlignCenter)

        # טעינת תמונות הקוביות לרשימה
        self.dice_images = [
            QPixmap("Dice-Images/Dice-1.png").scaled(100, 100),
            QPixmap("Dice-Images/Dice-2.png").scaled(100, 100),
            QPixmap("Dice-Images/Dice-3.png").scaled(100, 100),
            QPixmap("Dice-Images/Dice-4.png").scaled(100, 100),
            QPixmap("Dice-Images/Dice-5.png").scaled(100, 100),
            QPixmap("Dice-Images/Dice-6.png").scaled(100, 100)
        ]

        # הצגת תמונות התחלתיות
        self.dice1_label.setPixmap(self.dice_images[0])
        self.dice2_label.setPixmap(self.dice_images[0])

        # סידור אזור הגרף בצד השמאלי
        left_layout = QVBoxLayout()
        left_layout.setContentsMargins(10, 10, 10, 10)
        left_layout.addWidget(self.canvas)
        self.graph_frame.setLayout(left_layout)

        # סידור כל קובייה עם הכותרת שלה
        dice1_layout = QVBoxLayout()
        dice1_layout.setSpacing(6)
        dice1_layout.addWidget(self.dice1_label)
        dice1_layout.addWidget(self.dice1_title_label)

        dice2_layout = QVBoxLayout()
        dice2_layout.setSpacing(6)
        dice2_layout.addWidget(self.dice2_label)
        dice2_layout.addWidget(self.dice2_title_label)

        # סידור שתי הקוביות זו לצד זו ובמרכז
        dice_layout = QHBoxLayout()
        dice_layout.setSpacing(15)
        dice_layout.addStretch()
        dice_layout.addLayout(dice1_layout)
        dice_layout.addLayout(dice2_layout)
        dice_layout.addStretch()

        # סידור הכותרת והערך של הסכום הנוכחי
        sum_layout = QVBoxLayout()
        sum_layout.setSpacing(4)
        sum_layout.addWidget(self.sum_title_label)
        sum_layout.addWidget(self.sum_label)

        # סידור כפתורי ההטלה המרובה בשורה אופקית
        multi_roll_layout = QHBoxLayout()
        multi_roll_layout.setSpacing(8)
        multi_roll_layout.addWidget(self.roll_10_button, 1)
        multi_roll_layout.addWidget(self.roll_20_button, 1)
        multi_roll_layout.addWidget(self.roll_50_button, 1)
        multi_roll_layout.addWidget(self.roll_100_button, 1)

        # סידור הכפתורים זה מתחת לזה
        buttons_layout = QVBoxLayout()
        buttons_layout.setSpacing(10)
        buttons_layout.addWidget(self.roll_button)
        buttons_layout.addLayout(multi_roll_layout)
        buttons_layout.addWidget(self.reset_button)

        # סידור שורת מספר ההטלות
        total_rolls_layout = QHBoxLayout()
        total_rolls_layout.addWidget(self.total_rolls_title_label)
        total_rolls_layout.addStretch()
        total_rolls_layout.addWidget(self.total_rolls_label)

        # סידור שורת ממוצע הסכומים
        average_layout = QHBoxLayout()
        average_layout.addWidget(self.average_title_label)
        average_layout.addStretch()
        average_layout.addWidget(self.average_label)

        # איחוד שורות הנתונים
        stats_layout = QVBoxLayout()
        stats_layout.setSpacing(12)
        stats_layout.addLayout(total_rolls_layout)
        stats_layout.addLayout(average_layout)

        # סידור הרכיבים בצד הימני
        right_layout = QVBoxLayout()
        right_layout.setSpacing(20)
        right_layout.addLayout(dice_layout)
        right_layout.addLayout(sum_layout)
        right_layout.addLayout(buttons_layout)
        right_layout.addWidget(self.divider)
        right_layout.addLayout(stats_layout)
        right_layout.addStretch()
        right_layout.addWidget(self.about_button)

        # יצירת הפריסה הראשית של החלון (כשני שליש לגרף משמאל וכשליש לפקדים מימין)
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(25)
        main_layout.addWidget(self.graph_frame, 2)
        main_layout.addLayout(right_layout, 1)

        self.setLayout(main_layout)

        # חיבור כפתור ההטלה לפונקציית הטלת הקוביות
        self.roll_button.clicked.connect(self.roll_dice)
        self.roll_10_button.clicked.connect(self.roll_10)
        self.roll_20_button.clicked.connect(self.roll_20)
        self.roll_50_button.clicked.connect(self.roll_50)
        self.roll_100_button.clicked.connect(self.roll_100)
        # חיבור כפתור האיפוס
        self.reset_button.clicked.connect(self.reset_dice)
        # חיבור כפתור אודות
        self.about_button.clicked.connect(self.about_clicked)

        # ציור הגרף הראשוני
        self.update_graph()

        # פתיחת חלון אודות
    def about_clicked(self):
        self.about_window.show()

    # הטלת שתי קוביות ועדכון התצוגה והגרף
    def roll_dice(self):
        # הגרלת שני מספרים שלמים בלתי תלויים בין 1 ל-6
        dice1 = np.random.randint(1, 7)
        dice2 = np.random.randint(1, 7)

        # חישוב סכום שתי הקוביות
        dice_sum = dice1 + dice2

        # עדכון תמונות הקוביות
        self.dice1_label.setPixmap(self.dice_images[dice1 - 1])
        self.dice2_label.setPixmap(self.dice_images[dice2 - 1])

        # עדכון מערך הספירה של הסכומים
        self.sum_counts[dice_sum - 2] += 1

        # עדכון תווית הסכום הנוכחי
        self.sum_label.setText(str(dice_sum))

        # חישוב ועדכון מספר ההטלות הכולל
        total_rolls = np.sum(self.sum_counts)
        self.total_rolls_label.setText(str(total_rolls))

        # חישוב ועדכון ממוצע הסכומים
        total_sum = np.sum(self.sum_counts * self.x_values)
        average_sum = total_sum / total_rolls
        self.average_label.setText(f"{average_sum:.2f}")

        # עדכון גרף ההתפלגות
        self.update_graph()

        # ביצוע 10 הטלות
    def roll_10(self):
        self.roll_multiple(10)

    # ביצוע 20 הטלות
    def roll_20(self):
        self.roll_multiple(20)

    # ביצוע 50 הטלות
    def roll_50(self):
        self.roll_multiple(50)

    # ביצוע 100 הטלות
    def roll_100(self):
        self.roll_multiple(100)


        # ביצוע מספר הטלות בבת אחת
    def roll_multiple(self, n):

        # הגרלת מערך ערכים עבור כל קובייה
        dice1 = np.random.randint(1, 7, n)
        dice2 = np.random.randint(1, 7, n)

        # חישוב סכומי הקוביות בכל ההטלות
        dice_sums = dice1 + dice2

        # ספירת מספר ההופעות של כל סכום
        new_counts = np.array([
            np.sum(dice_sums == 2),
            np.sum(dice_sums == 3),
            np.sum(dice_sums == 4),
            np.sum(dice_sums == 5),
            np.sum(dice_sums == 6),
            np.sum(dice_sums == 7),
            np.sum(dice_sums == 8),
            np.sum(dice_sums == 9),
            np.sum(dice_sums == 10),
            np.sum(dice_sums == 11),
            np.sum(dice_sums == 12)
        ])

        # הוספת התוצאות למערך המונים הקיים
        self.sum_counts += new_counts

        # הצגת תמונות הקוביות מההטלה האחרונה
        self.dice1_label.setPixmap(self.dice_images[dice1[-1] - 1])
        self.dice2_label.setPixmap(self.dice_images[dice2[-1] - 1])

        # הצגת סכום ההטלה האחרונה
        self.sum_label.setText(str(dice_sums[-1]))

        # עדכון מספר ההטלות הכולל
        total_rolls = np.sum(self.sum_counts)
        self.total_rolls_label.setText(str(total_rolls))

        # חישוב ועדכון ממוצע הסכומים
        total_sum = np.sum(self.sum_counts * self.x_values)
        average_sum = total_sum / total_rolls
        self.average_label.setText(f"{average_sum:.2f}")

        # עדכון גרף ההתפלגות
        self.update_graph()

    # עדכון גרף ההתפלגות
    def update_graph(self):
        self.ax.clear()

        # הגדרת רקע לבן לגרף
        self.fig.patch.set_facecolor("#FFFFFF")
        self.ax.set_facecolor("#FFFFFF")

        # שרטוט גרף העמודות בצבע התואם לכפתור ההטלה הראשי
        bars = self.ax.bar(self.x_values, self.sum_counts, color="#2563EB", width=0.68)

        # שרטוט קו רציף העוקב אחר גובה העמודות
        self.ax.plot(
            self.x_values,
            self.sum_counts,
            color="#1E3A8A",
            linewidth=0.9,
            marker="o",
            markersize=3.5
        )

        # הצגת מספר ההופעות מעל עמודות הגדולות מאפס בלבד
        labels = np.where(self.sum_counts > 0, self.sum_counts.astype(str), "")
        self.ax.bar_label(bars, labels=labels, padding=6, color="#1E293B", fontsize=10)

        # הגדרת כותרות וערכי צירים בצבע כחול-אפור כהה
        self.ax.set_title("Sum Distribution", fontsize=14, fontweight="bold", color="#1E293B", pad=14)
        self.ax.set_xlabel("Dice sum", fontsize=11, color="#1E293B", labelpad=8)
        self.ax.set_ylabel("Frequency", fontsize=11, color="#1E293B", labelpad=8)
        self.ax.set_xticks(self.x_values)

        # קביעת תחילת ציר Y באפס והשארת מרווח לתווית העליונה
        max_count = np.max(self.sum_counts)
        if max_count == 0:
            self.ax.set_ylim(0, 5)
        else:
            self.ax.set_ylim(0, max_count * 1.15 + 1)

        # עיצוב נקי של הצירים, השנתות וקווי הרשת
        self.ax.spines["top"].set_visible(False)
        self.ax.spines["right"].set_visible(False)
        self.ax.spines["left"].set_color("#94A3B8")
        self.ax.spines["bottom"].set_color("#94A3B8")
        self.ax.tick_params(colors="#475569", labelsize=10)
        self.ax.grid(axis="y", color="#E2E8F0", linestyle="-", linewidth=0.8)
        self.ax.set_axisbelow(True)

        self.fig.tight_layout()
        self.canvas.draw()

        # איפוס הקוביות והנתונים
    def reset_dice(self):

        # איפוס מערך המונים
        self.sum_counts = np.zeros(11, dtype=int)

        # החזרת תמונות הקוביות למצב ההתחלתי
        self.dice1_label.setPixmap(self.dice_images[0])
        self.dice2_label.setPixmap(self.dice_images[0])

        # איפוס הנתונים המוצגים
        self.sum_label.setText("-")
        self.total_rolls_label.setText("0")
        self.average_label.setText("-")

        # עדכון הגרף לאחר האיפוס
        self.update_graph()

# הפעלת התוכנית
if __name__ == "__main__":
    app = QApplication()

    # טעינת קובץ העיצוב
    with open("style.qss", "r", encoding="utf-8") as file:
        app.setStyleSheet(file.read())

    window = DiceWindow()
    window.show()
    app.exec()