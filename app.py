from tkinter import *
from PIL import Image, ImageTk

def jpegcam():
    new_window = Toplevel(root)
    new_window.title("Изображение")

    img = Image.open('cam.jpg')
    photo = ImageTk.PhotoImage(img)

    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def jpegmk():
    new_window = Toplevel(root)
    new_window.title("Изображение")

    img = Image.open('mk.jpg')
    photo = ImageTk.PhotoImage(img)

    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def jpegdat():
    new_window = Toplevel(root)
    new_window.title("Изображение")

    img = Image.open('dat.jpg')
    photo = ImageTk.PhotoImage(img)

    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def jpegter():
    new_window = Toplevel(root)
    new_window.title("Изображение")

    img = Image.open('ter.jpg')
    photo = ImageTk.PhotoImage(img)

    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def xarcam():
    new_window = Toplevel(root)
    new_window.title("Изображение")

    img = Image.open('xarcam.jpg')
    photo = ImageTk.PhotoImage(img)

    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def xarmk():
    new_window = Toplevel(root)
    new_window.title("Изображение")

    img = Image.open('xarmk.jpg')
    photo = ImageTk.PhotoImage(img)

    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def xardat():
    new_window = Toplevel(root)
    new_window.title("Изображение")

    img = Image.open('xardat.jpg')
    photo = ImageTk.PhotoImage(img)

    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def xarter():
    new_window = Toplevel(root)
    new_window.title("Изображение")

    img = Image.open('xarter.jpg')
    photo = ImageTk.PhotoImage(img)

    label = Label(new_window, image=photo)
    label.image = photo
    label.pack()

def funcam1():
    new_window = Toplevel(root)
    new_window.title("Характеристика")

    label = Label(new_window, text="Фото- и видеосъемка видимого спектра света."
                                   "\nВозможность записи неподвижных изображений и видеозаписей."
                                   "\nПодключение к внешним устройствам (например, компьютеру).")
    label.pack(padx=20, pady=20)

def funcam2():
    new_window = Toplevel(root)
    new_window.title("Характеристика")

    label = Label(new_window, text="Обнаружение теплового излучения объектов."
                                   "\nОпределение температуры поверхности предметов."
                                   "\nПрименение в системах видеонаблюдения и контроля состояния оборудования.")
    label.pack(padx=20, pady=20)

def funmk1():
    new_window = Toplevel(root)
    new_window.title("Характеристика")

    label = Label(new_window, text="Открытая аппаратная платформа, удобная для прототипирования."
                                   "\nШирокий выбор библиотек и примеров проектов."
                                   "\nПростота программирования благодаря встроенной среде разработки.")
    label.pack(padx=20, pady=20)

def funmk2():
    new_window = Toplevel(root)
    new_window.title("Характеристика")

    label = Label(new_window, text="Интеграция Wi-Fi модуля для беспроводной связи."
                                   "\nПоддержка IoT-приложений и удаленного управления устройствами."
                                   "\nНизкое энергопотребление и компактные размеры.")
    label.pack(padx=20, pady=20)

def fundat1():
    new_window = Toplevel(root)
    new_window.title("Характеристика")

    label = Label(new_window, text="Регистрация изменений температуры окружающей среды, вызванных движением объекта."
                                   "\nИспользуется в охранных сигнализациях и автоматическом управлении светом.")
    label.pack(padx=20, pady=20)

def fundat2():
    new_window = Toplevel(root)
    new_window.title("Характеристика")

    label = Label(new_window, text="Излучение ультразвуковых волн и измерение отраженных сигналов."
                                   "\nПрименяется в робототехнике и навигационных устройствах.")
    label.pack(padx=20, pady=20)

def funter1():
    new_window = Toplevel(root)
    new_window.title("Характеристика")

    label = Label(new_window, text="Цифровая система регулировки температуры с использованием датчиков и микропроцессоров."
                                   "\nТочность поддержания заданной температуры."
                                   "\nАвтоматическое переключение режимов отопления и охлаждения.")
    label.pack(padx=20, pady=20)

def funter2():
    new_window = Toplevel(root)
    new_window.title("Характеристика")

    label = Label(new_window, text="Использование биметаллических пластин или капиллярных трубок для измерения температуры."
                                   "\nРучная настройка температуры с помощью поворотного регулятора."
                                   "\nУстойчивость к электромагнитным помехам.")
    label.pack(padx=20, pady=20)


root = Tk()
mainmenu = Menu(root)
root.config(menu=mainmenu)

filemenu = Menu(mainmenu, tearoff=0)
filemenu.add_command(label="Сохранить...")
filemenu.add_command(label="Выход")

jpegmenu = Menu(mainmenu, tearoff=0)
jpegmenu.add_command(label="Камера", command=jpegcam)
jpegmenu.add_command(label="Микроконтроллер", command=jpegmk)
jpegmenu.add_command(label="Датчик движения", command=jpegdat)
jpegmenu.add_command(label="Термостат", command=jpegter)

xarmenu = Menu(mainmenu, tearoff=0)
xarmenu.add_command(label="Камера", command=xarcam)
xarmenu.add_command(label="Микроконтроллер", command=xarmk)
xarmenu.add_command(label="Датчик движения", command=xardat)
xarmenu.add_command(label="Термостат", command=xarter)

funmenu = Menu(mainmenu, tearoff=0)

funmenu2 = Menu(funmenu, tearoff=0)
funmenu2.add_command(label="Обычная камера", command=funcam1)
funmenu2.add_command(label="Инфракрасная камера", command=funcam2)

funmenu.add_cascade(label="Камера",menu=funmenu2)

funmenu3 = Menu(funmenu, tearoff=0)
funmenu3.add_command(label="Arduino", command=funmk1)
funmenu3.add_command(label="ESP", command=funmk2)

funmenu.add_cascade(label="Микроконтроллер",menu=funmenu3)

funmenu4 = Menu(funmenu, tearoff=0)
funmenu4.add_command(label="Инфракрасный", command=fundat1)
funmenu4.add_command(label="Ультразвуковой", command=fundat2)

funmenu.add_cascade(label="Датчик движения",menu=funmenu4)

funmenu5 = Menu(funmenu, tearoff=0)
funmenu5.add_command(label="Электронный", command=funter1)
funmenu5.add_command(label="Механический", command=funter2)

funmenu.add_cascade(label="Термостат",menu=funmenu5)

mainmenu.add_cascade(label="Файл", menu=filemenu)
mainmenu.add_cascade(label="Изображение", menu=jpegmenu)
mainmenu.add_cascade(label="Характеристики", menu=xarmenu)
mainmenu.add_cascade(label="Функции", menu=funmenu)

root.mainloop()