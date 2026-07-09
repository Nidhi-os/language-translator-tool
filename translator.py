from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

def translate_text():
    text = text_input.get("1.0", END).strip()

    source = source_lang.get()
    target = target_lang.get()

    translated = GoogleTranslator(
        source=source,
        target=target
    ).translate(text)

    result.delete("1.0", END)
    result.insert(END, translated)

root = Tk()
root.title("Language Translator")
root.geometry("500x400")

Label(root, text="Enter Text").pack()

text_input = Text(root, height=5)
text_input.pack(fill="x", padx=10)

frame = Frame(root)
frame.pack(pady=10)

source_lang = StringVar(value="auto")
target_lang = StringVar(value="es")

ttk.Combobox(
    frame,
    textvariable=source_lang,
    values=["auto", "en", "es", "fr", "de", "hi"]
).grid(row=0, column=0, padx=10)

ttk.Combobox(
    frame,
    textvariable=target_lang,
    values=["en", "es", "fr", "de", "hi"]
).grid(row=0, column=1, padx=10)

Button(
    root,
    text="Translate",
    command=translate_text
).pack()

Label(root, text="Translated Text").pack()

result = Text(root, height=5)
result.pack(fill="x", padx=10)

root.mainloop()