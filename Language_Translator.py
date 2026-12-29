
from tkinter import *
from googletrans import Translator

# Initialize Translator
translator = Translator()

# Main Window
root = Tk()
root.title("AI Language Translation Tool")
root.geometry("700x600")
root.config(bg="lightblue")

# Heading
title = Label(
    root,
    text="AI LANGUAGE TRANSLATOR",
    font=("Arial", 22, "bold"),
    bg="lightblue"
)
title.pack(pady=20)

# Input Label
Label(
    root,
    text="Enter Your Text:",
    font=("Arial", 13),
    bg="lightblue"
).pack()

# Input Box
input_text = Text(root, height=5, width=60)
input_text.pack(pady=10)

# Language Selection
Label(
    root,
    text="Select Target Language:",
    font=("Arial", 13),
    bg="lightblue"
).pack(pady=5)

languages = {
    "Telugu": "te",
    "Hindi": "hi",
    "English": "en",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "Spanish": "es",
    "German": "de"
}

selected_language = StringVar()
selected_language.set("Telugu")

language_menu = OptionMenu(
    root,
    selected_language,
    *languages.keys()
)
language_menu.config(font=("Arial", 12))
language_menu.pack(pady=5)

# Output Label
Label(
    root,
    text="Translated Output:",
    font=("Arial", 13),
    bg="lightblue"
).pack(pady=10)

# Output Box
output_text = Text(root, height=5, width=60)
output_text.pack(pady=10)


# Translation Function
def translate():

    text = input_text.get("1.0", END).strip()

    output_text.delete("1.0", END)

    if text == "":
        output_text.insert(END, "Please enter some text!")
        return

    try:
        target = languages[selected_language.get()]

        result = translator.translate(
            text,
            dest=target
        )

        output_text.insert(END, result.text)

    except Exception as error:
        output_text.insert(
            END,
            "Translation failed. Check internet connection.\n"
            + str(error)
        )


# Clear Function
def clear_text():
    input_text.delete("1.0", END)
    output_text.delete("1.0", END)


# Translate Button
translate_button = Button(
    root,
    text="TRANSLATE",
    command=translate,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold"),
    width=15
)
translate_button.pack(pady=10)

# Clear Button
clear_button = Button(
    root,
    text="CLEAR",
    command=clear_text,
    bg="red",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15
)
clear_button.pack(pady=5)

# Run Application
root.mainloop()
