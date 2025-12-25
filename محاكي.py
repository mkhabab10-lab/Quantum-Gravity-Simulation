# ============================================================
# PROJECT: Quantum Spacetime Simulation
# AUTHOR: [محمد خباب]
# DATE: 2025-12-25
# LICENSE: MIT License
# DESCRIPTION: 10D Gravitational Well Modeling for Quantum Research
# REPOSITORY: https://github.com/mkhabab10-lab/Quantum-Gravity-Simulation
# ============================================================
import matplotlib

matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np


# 1. بناء النموذج الفيزيائي (رسم البئر مرة واحدة لضمان ظهوره)
def build_stable_model():
    fig = plt.figure(figsize=(10, 8), facecolor='black')
    ax = fig.add_subplot(111, projection='3d', facecolor='black')

    # إحداثيات انحناء الزمكان
    r = np.linspace(1, 10, 45)
    theta = np.linspace(0, 2 * np.pi, 45)
    R, Theta = np.meshgrid(r, theta)
    Z = -1 / R
    X, Y = R * np.cos(Theta), R * np.sin(Theta)

    # رسم بئر الجاذبية (الألوان والخطوط)
    # ملاحظة: رسمناه هنا خارج الحلقة لضمان عدم اختفائه
    ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.7, antialiased=True)
    ax.plot_wireframe(X, Y, Z, color='cyan', alpha=0.3, linewidth=0.5)

    # تثبيت إطار الإحداثيات (المكعب)
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.set_zlim(-1, 0)

    # إعدادات العرض
    ax.set_title("Quantum Spacetime Simulation (Confirmed Output)", color='white', fontsize=15)
    ax.set_axis_off()

    return fig, ax


fig, ax = build_stable_model()
plt.ion()
plt.show()

# التحكم في الإغلاق الآمن
keep_running = True


def on_close(event):
    global keep_running
    keep_running = False


fig.canvas.mpl_connect('close_event', on_close)

print("المحاكاة تعمل الآن... البئر ثابت في الذاكرة والكاميرا تتحرك.")

angle = 0
try:
    while keep_running:
        # السر في الثبات: لا نمسح الرسم (No ax.clear) بل نغير زاوية الرؤية فقط
        ax.view_init(elev=30, azim=angle)

        plt.draw()
        plt.pause(0.01)  # سرعة مناسبة لمعالج i5

        angle = (angle + 1) % 360

except Exception:
    pass
finally:
    plt.ioff()
    plt.show(block=True)