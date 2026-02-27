import customtkinter as ctk


class DiabetesTest(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Diabetes AI Wizard")
        self.geometry("1000x700")
        self.progress = ctk.CTkProgressBar(self, width=600)
        self.progress.pack(pady=20)
        self.progress.set(0)
        self.data = {}
        self.step1_age()

    def step1_age(self):
        self.clear_screen()

        label = ctk.CTkLabel(self, text="What age are you?", font=("Roboto", 16))
        label.pack(pady=10)

        self.entry_age = ctk.CTkEntry(self, placeholder_text="Ex: 21")
        self.entry_age.pack(pady=10)

        btn = ctk.CTkButton(self, text="Continue", command=self.go_to_step2)
        btn.pack(padx=20, pady=10)

    def go_to_step2(self):
        self.data['age'] = self.entry_age.get()
        self.step2_gender()

    def step2_gender(self):
        self.clear_screen()

        label = ctk.CTkLabel(self, text="What is your gender?", font=("Roboto", 16))
        label.pack(pady=10)

        self.gender_var = ctk.StringVar(value="Male")
        dropdown = ctk.CTkOptionMenu(self, values=["Male", "Female"], variable=self.gender_var)
        dropdown.pack(pady=10)

        btn = ctk.CTkButton(self, text="Continue", command=self.go_to_step3)
        btn.pack(padx=20, pady=10)

        self.progress.set(0.5)
    def go_to_step3(self):
        self.data['gender'] = 1 if self.gender_var.get() == "Male" else 0
        self.step3_fq()

    def step3_fq(self):
        self.clear_screen()

        label = ctk.CTkLabel(self, text="Do you feel thirsty?", font=("Roboto", 16))
        label.pack(pady=10)

        btn_yes = ctk.CTkButton(self, text="YES", command=lambda:self.save_step3(1))
        btn_yes.pack(pady=10, padx=20)

        btn_no = ctk.CTkButton(self, text="NO", command=lambda:self.save_step3(0))
        btn_no.pack(pady=10, padx=20)

        self.progress.set(1)
    def save_step3(self, val):
        self.data['thirsty'] = val
        self.step3_sq()
    def step3_sq(self):
        self.clear_screen()
        label = ctk.CTkLabel(self, text=f"Date procesate pentru AI: {self.data}")
        label.pack(pady=10)
    def clear_screen(self):
        for widget in self.winfo_children():
            if widget != self.progress:
                widget.destroy()
if __name__ == "__main__":
    app = DiabetesTest()
    app.mainloop()