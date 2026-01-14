import tkinter as tk
from tkinter import scrolledtext
import json
#user message
def send_message(event=None):
    user_message = user_input.get()
    if user_message.strip():
        chat_history.insert(tk.END, "You: " + user_message + "\n")
        bot_response = generate_response(user_message)
        chat_history.insert(tk.END, "Bot: " + bot_response + "\n")
        user_input.delete(0, tk.END)

#chatbot ressponse
with open("responses.json", "r") as file:
    response_data = json.load(file)
def generate_response(message):
    message = message.lower()
    for entry in response_data:
        for keyword in entry["keywords"]:
            if keyword in message:
                return entry["response"]
    return "I didn't quite understand that. Could you rephrase?"

root = tk.Tk()
root.title("Chatbot with Tkinter")

#chat
chat_history = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=100, height=20, fg="#000000",bg="#e2e9f1",font=("Arial",12,"bold"))
chat_history.grid(row=0, column=0, padx=10, pady=10, columnspan=2)

#input
def on_click(event):
    if user_input.get() == "Let's chat...":
        user_input.delete(0, tk.END)         
        user_input.config(fg="black")        

def on_out(event):
    if user_input.get() == "":
        user_input.insert(0, "Let's chat...")  
        user_input.config(fg="grey")
        

user_input = tk.Entry(root, width=58,font=("Arial",18,"bold"),fg="grey",bg="#e2e9f1")
user_input.insert(0,"Let's chat...")
user_input.grid(row=1, column=0, padx=10, pady=10)

user_input.bind("<FocusIn>", on_click)
user_input.bind("<FocusOut>", on_out)

#send button
send_button = tk.Button(root, text="Send->", command=send_message,padx=10, pady=3)
send_button.grid(row=1, column=1, pady=10)

user_input.bind("<Return>", send_message)
root.bind("<Return>", send_message)


#to run
root.mainloop()