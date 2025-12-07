import matplotlib.pyplot as plt
import seaborn as sns

import matplotlib.pyplot as plt
import seaborn as sns

# ======================
# Розділ 1: Хронологія ОС
# ======================
years = [1984, 1996, 2001, 2005, 2006, 2020]
macos_events = ["System 1", "NeXT", "Mac OS X", "-", "Intel", "Apple Silicon"]
opensuse_events = ["-", "-", "-", "OpenSUSE", "-", "-"]

plt.figure(figsize=(12,3))
plt.plot(years, [2]*len(years), 'ro', label='macOS')
plt.plot(years, [1]*len(years), 'bo', label='OpenSUSE')
for i, txt in enumerate(macos_events):
    plt.text(years[i], 2.05, txt, ha='center', fontsize=8)
for i, txt in enumerate(opensuse_events):
    if txt != "-":
        plt.text(years[i], 0.95, txt, ha='center', fontsize=8)
plt.yticks([1,2], ['OpenSUSE','macOS'])
plt.title("Хронологія розвитку macOS та OpenSUSE")
plt.xlabel("Рік")
plt.grid(axis='x')
plt.legend()
plt.tight_layout()
plt.show()


# ======================
# Розділ 2: Цільова аудиторія (Pie Chart)
# ======================
audience_labels = ['Дизайн/мультимедіа', 'Розробка', 'Офіс', 'Сервер/універсальна']
macos_sizes = [40, 30, 30, 0]
opensuse_sizes = [10, 30, 20, 40]

fig, axs = plt.subplots(1,2, figsize=(10,5))
axs[0].pie(macos_sizes, labels=audience_labels, autopct='%1.1f%%', startangle=90)
axs[0].set_title("Цільова аудиторія macOS")
axs[1].pie(opensuse_sizes, labels=audience_labels, autopct='%1.1f%%', startangle=90)
axs[1].set_title("Цільова аудиторія OpenSUSE")
plt.tight_layout()
plt.show()


# ======================
# Розділ 3: Архітектура (Stacked blocks)
# ======================
fig, axs = plt.subplots(1,2, figsize=(10,6))

# macOS architecture
macos_layers = ['Ядро XNU', 'Core OS', 'Core Services', 'Cocoa/Media APIs', 'Aqua GUI']
y_pos = range(len(macos_layers))
axs[0].barh(y_pos, [1]*len(macos_layers), color='skyblue')
axs[0].set_yticks(y_pos)
axs[0].set_yticklabels(macos_layers)
axs[0].invert_yaxis()
axs[0].set_title("Архітектура macOS")
axs[0].set_xticks([])

# OpenSUSE architecture
opensuse_layers = ['Ядро Linux', 'GNU-бібліотеки', 'Системні служби', 'Графічне середовище']
y_pos2 = range(len(opensuse_layers))
axs[1].barh(y_pos2, [1]*len(opensuse_layers), color='lightgreen')
axs[1].set_yticks(y_pos2)
axs[1].set_yticklabels(opensuse_layers)
axs[1].invert_yaxis()
axs[1].set_title("Архітектура OpenSUSE")
axs[1].set_xticks([])

plt.tight_layout()
plt.show()


# ======================
# Розділ 4: Апаратна підтримка (Bar Chart)
# ======================
platforms = ['MacBook/iMac', 'Mac Mini', 'Mac Pro', 'ПК/ноутбуки', 'Сервери', 'ARM-пристрої']
macos_support = [1,1,1,0,0,0]
opensuse_support = [0,0,0,1,1,1]

x = range(len(platforms))
plt.figure(figsize=(10,5))
plt.bar([i-0.15 for i in x], macos_support, width=0.3, label='macOS', color='skyblue')
plt.bar([i+0.15 for i in x], opensuse_support, width=0.3, label='OpenSUSE', color='lightgreen')
plt.xticks(x, platforms, rotation=30)
plt.ylabel("Підтримка (1 = так, 0 = ні)")
plt.title("Апаратна підтримка macOS та OpenSUSE")
plt.legend()
plt.tight_layout()
plt.show()


# ======================
# Розділ 5: Керування ресурсами, процесами, потоками
# ======================
mechanisms = ['Автоматичне планування', 'Балансування потоків', 'Ручне налаштування', 'Cgroups']
macos_values = [1, 1, 0, 0]      # macOS: автоматизація, GCD
opensuse_values = [0, 0, 1, 1]   # OpenSUSE: ручне налаштування, cgroups

x = range(len(mechanisms))
plt.figure(figsize=(10,5))
plt.bar([i-0.15 for i in x], macos_values, width=0.3, label='macOS', color='skyblue')
plt.bar([i+0.15 for i in x], opensuse_values, width=0.3, label='OpenSUSE', color='lightgreen')
plt.xticks(x, mechanisms, rotation=20)
plt.ylabel("Підтримка (1 = так, 0 = ні)")
plt.title("Механізми керування ресурсами та потоками")
plt.legend()
plt.tight_layout()
plt.show()


# ======================
# Розділ 6: Багатозадачність
# ======================
tasks = ['Передвикторна', 'Контроль фонових процесів', 'Віртуальні робочі столи']
macos_values = [1, 1, 1]
opensuse_values = [1, 0, 1]

x = range(len(tasks))
plt.figure(figsize=(8,4))
plt.bar([i-0.15 for i in x], macos_values, width=0.3, label='macOS', color='skyblue')
plt.bar([i+0.15 for i in x], opensuse_values, width=0.3, label='OpenSUSE', color='lightgreen')
plt.xticks(x, tasks, rotation=20)
plt.ylabel("Підтримка (1 = так, 0 = ні)")
plt.title("Реалізація багатозадачності")
plt.legend()
plt.tight_layout()
plt.show()


# ======================
# Розділ 7: Файлові системи
# ======================
fs = ['APFS', 'HFS+', 'ext4', 'Btrfs', 'XFS']
macos_support = [1, 0.3, 0, 0, 0]  # HFS+ частково історично
opensuse_support = [0, 0, 1, 1, 1]

x = range(len(fs))
plt.figure(figsize=(8,4))
plt.bar([i-0.15 for i in x], macos_support, width=0.3, label='macOS', color='skyblue')
plt.bar([i+0.15 for i in x], opensuse_support, width=0.3, label='OpenSUSE', color='lightgreen')
plt.xticks(x, fs, rotation=20)
plt.ylabel("Підтримка")
plt.title("Файлові системи ОС")
plt.legend()
plt.tight_layout()
plt.show()


# ======================
# Розділ 8: Керування продуктивністю
# ======================
perf_features = ['Автоматизація потоків', 'Контроль фонових процесів', 'Моніторинг', 'Конфігурація ядра']
macos_values = [1,1,1,0]
opensuse_values = [0,0,1,1]

x = range(len(perf_features))
plt.figure(figsize=(10,5))
plt.bar([i-0.15 for i in x], macos_values, width=0.3, label='macOS', color='skyblue')
plt.bar([i+0.15 for i in x], opensuse_values, width=0.3, label='OpenSUSE', color='lightgreen')
plt.xticks(x, perf_features, rotation=20)
plt.ylabel("Підтримка (1 = так, 0 = ні)")
plt.title("Механізми керування продуктивністю")
plt.legend()
plt.tight_layout()
plt.show()


# ======================
# Розділ 9: Безпека та приватність
# ======================
security_features = ['SIP / AppNap', 'FileVault', 'SELinux/AppArmor', 'Політики доступу', 'Оновлення безпеки']
macos_values = [1,1,0,1,1]
opensuse_values = [0,0,1,1,1]

x = range(len(security_features))
plt.figure(figsize=(12,5))
plt.bar([i-0.15 for i in x], macos_values, width=0.3, label='macOS', color='skyblue')
plt.bar([i+0.15 for i in x], opensuse_values, width=0.3, label='OpenSUSE', color='lightgreen')
plt.xticks(x, security_features, rotation=25)
plt.ylabel("Підтримка (1 = так, 0 = ні)")
plt.title("Безпека та приватність в ОС")
plt.legend()
plt.tight_layout()
plt.show()
