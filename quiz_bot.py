import tkinter as tk
from tkinter import messagebox

quiz_data=[
    {"question":"what is the capital of India?",
     "options":["delhi","pune","mumbai","chennai"],
     "answer":"delhi"
    },
    {"question":"which planet is known as the red planet?",
     "options":["earth","mars","saturn","neptune"],
     "answer":"mars"
    },
    {"question":"what is the hardest natural substance on earth?",
     "options":["carbon","graphite","diamond","gold"],
     "answer":"diamond"
    },
    {"question":"what is the largest organ in the human body?",
     "options":["heart","brain","lungs","skin"],
     "answer":"skin"
    },
    {"question":"how many continents are there in the world?",
     "options":["7","6","5","4"],
     "answer":"7"
    }
]
class Quiz_bot:
   def __init__(self,root):
       self.root=root
       self.root.title("Quiz bot")
       self.root.geometry("500x400")
       self.score=0
       self.q_index=0
       self.selected_answer = tk.StringVar()

       self.area=tk.Text(root,height=15,weight=55,state="disabled",wrap="word")
       self.area.pack(pady=10)
       self.options=tk.Frame(root)
       self.options.pack()
       self.next=tk.Button(root,text="next")
       self.next.pack(pady=10)
       self.show_question()

   def insert_area(self,text):
       self.area.config(state="normal")
       self.area.insert(tk.END,text+"\n")
       self.area.config(state="disabled")
       self.area.see(tk.END)
   def show_question(self):
      for i in self.options.winfo_children():
           i.destroy()
      if self.q_index<len(quiz_data):
           q_data=quiz_data[self.q_index]
           self.insert_chat(f"bot:{q_data["question"]}")
           self.selected_answer.set(None)
           for option in q_data["options"]:
               rb=tk.Radiobutton(self.options,text=option,variable=self.selected_answer,value=option)
               rb.pack(anchor="w")
      else:
           self.show_result()
   def next_question(self):
       if self.q_index<len(quiz_data):
           selected=self.selected_answer.get()
           if selected=="":
               messagebox.showwarning("warning","please select an option")
               return
           q_data=quiz_data[self.q_index]
           if selected==q_data["answer"]:
               self.score+=1
               self.insert_area("you:"+selected)
               self.insert_area("bot:correct")
           else:
               self.insert_area("you: "+selected)
               self.insert_area(f"bot: wrong! correct answer:{q_data["answer"]}")
           self.q_index+=1
           self.show_question()
   def show_result(self):
       self.insert_area(f"bot:quiz over! your score:{self.score}/{len(quiz_data)}")
       self.next_btn.config(state="disabled")
if __name__ == "__main__" :
    root=tk.Tk()
    app=Quiz_bot(root)
    root.mainloop()




