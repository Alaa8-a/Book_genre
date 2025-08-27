import string
import tkinter as tk
#from tkinter import *
from nltk.stem import PorterStemmer
#from nltk.tokenize import word_tokenize
from tkinter import messagebox
#import sys
#remove a stop word is a commonly used word (such as “the”, “a”, “an”, “in”)
from nltk.corpus import stopwords
from tkinter import filedialog
#from tkinterPDFViewer import tkPDFViewer as pdf
import os
#from tkinter.ttk import *

", " .join(stopwords.words('english'))
# stem is for removing suffixes (-ed,-ize, -s,-de,mis) from a word 
ps = PorterStemmer()

#-----------------------------------------------------
with open('pos.txt','r') as file:
    positive = file.read()                           #1
    # split() treat every word as a list item
positive1 = positive.split()
positive2=[ps.stem(x) for x in positive1 ]
#--------------------------------------------

with open('Angry.txt','r') as file:                   #2
    Angry = file.read()
Angry1 = Angry.split()
Angry2=[ps.stem(x) for x in Angry1 ]
#--------------------------------------------
with open('Anxiety.txt','r') as file:                  #3
    Anxiety = file.read()
Anxiety1 = Anxiety.split()
Anxiety2=[ps.stem(x) for x in Anxiety1 ]
#--------------------------------------------
with open('Awe.txt','r') as file:                       #4
    Awe = file.read()
Awe1 = Awe.split()
Awe2=[ps.stem(x) for x in Awe1 ]
#--------------------------------------------
with open('bored.txt','r') as file:                     #5 
    bored = file.read()
bored1 = bored.split()
bored2=[ps.stem(x) for x in bored1 ]
#--------------------------------------------
with open('Disgust.txt','r') as file:                   #6
    Disgust = file.read()                           
Disgust1 = Disgust.split()
Disgust2=[ps.stem(x) for x in Disgust1 ]
#--------------------------------------------
with open('Enjoy.txt','r') as file:                     #7
    Enjoy = file.read()
Enjoy1 = Enjoy.split()
Enjoy2=[ps.stem(x) for x in Enjoy1 ]
#--------------------------------------------
with open('fear.txt','r') as file:                     #8
    fear = file.read()                             
fear1 = fear.split()
fear2=[ps.stem(x) for x in fear1 ]
#--------------------------------------------
with open('Grief.txt','r') as file:                    #9
    Grief = file.read()                               
Grief1 = Grief.split()
Grief2=[ps.stem(x) for x in Grief1 ]
#--------------------------------------------
with open('funny.txt','r') as file:                    #10
    funny= file.read()
Guilt1 = funny.split()
Guilt2=[ps.stem(x) for x in Guilt1 ]
#--------------------------------------------
with open('interest.txt','r') as file:                          #11
    interest = file.read()

interest1 = interest.split()
interest2=[ps.stem(x) for x in interest1 ]
#--------------------------------------------
with open('Romantic.txt','r') as file:                          #12
    Romantic = file.read()

Romantic1 = Romantic.split()
Romantic2=[ps.stem(x) for x in Romantic1 ]
#--------------------------------------------
with open('shame.txt','r') as file:                            #13
    shame = file.read()

shame1 = shame.split()
shame2=[ps.stem(x) for x in shame1 ]
#--------------------------------------------
with open('Shyness.txt','r') as file:                          #14
    Shyness = file.read()

Shyness1 = Shyness.split()
Shyness2=[ps.stem(x) for x in Shyness1 ]
#--------------------------------------------
with open('nav.txt','r') as file:                             #15
    negative = file.read()

negative1 = negative.split()
negative2=[ps.stem(x) for x in negative1]
#-----------------------------------------------------   
with open('s.txt','r') as file:
    s= file.read()

s1 = s.split()
s2=[ps.stem(x) for x in s1 ]


class file_browse():
    
      
    #def init(self):
    
            #pass
        
    def start(self):
        
        self.happy = 0
        self.sad = 0
        self.Angry = 0 
        self.Anxiety = 0
        self.Awe = 0
        self.Disgust = 0
        self.Enjoy = 0
        self.Grief = 0
        self.funny = 0 
        self.interest = 0 
        self.Romantic = 0
        self.shame = 0
        self. Shyness = 0
        self.bored = 0
        self.fear = 0

        for i in s2:
             for j in self.y:        
                 c = -1 
                 word = j.split()
                 for wo in word:
                     c += 1
             
                     if i == wo:
                         
                        if (ps.stem(word[c]) in positive2):
                            self.sad+=1
                            self.happy-=1
                        elif(ps.stem(word[c]) in negative2):
                            self.happy+=1
                            self.sad-=1
                        elif(ps.stem(word[c]) in bored2):
                             self.Enjoy+=1
                             self.bored-=1
                        elif(ps.stem(word[c]) in Guilt2):
                            self.angry+=1
                            self.funny-=1

        for i in negative2:
             for j in self.y:
                 if i  == j :
                     self.sad+=1

        for i in Angry2:
             for j in self.y:
                 if i  == j :
                     self.Angry+=1

        for i in positive2:
             for j in self. y:
                 if i == j:    
                     self.happy += 1
         
        for i in Anxiety2:
             for j in self.y:
                 if i  == j :
                     self.Anxiety+=1

        for i in Awe2:               
             for j in self.y:
                 if i  == j :
                     self.Awe+=1

        for i in bored2:              
             for j in self.y:
                 if i  == j :
                     self.bored+=1

        for i in fear2:              
             for j in self.y:
                 if i  == j :
                     self.fear+=1

        for i in interest2:               
             for j in self. y:
                 if i  == j :
                     self.interest+=1
                     
        for i in Guilt2:              
             for j in self.y:
                 if i  == j :
                     self.funny+=1

        for i in Romantic2:              
             for j in self. y:
                 if i  == j :
                     self.Romantic+=1


        for i in shame2:              
             for j in self.y:
                 if i  == j :
                     self.shame+=1

        for i in Shyness2:              
             for j in self.y:
                 if i  == j :
                     self.Shyness+=1

        for i in Grief2:              
             for j in self.y:
                 if i  == j :
                     self.Grief+=1

        for i in Enjoy2:              
             for j in self.y:
                 if i  == j :
                     self.Enjoy+=1

        for i in Disgust2:              
             for j in self.y:
                 if i  == j :
                     self.Disgust+=1

        self.t = (self.interest + self.happy + self.sad + self.Angry + self.Anxiety + self.Awe + self.Disgust + self.Enjoy + self.Romantic + self.funny + self.bored + self.shame + self.Shyness + self.fear + self.Grief )
        self.w=[self.happy ,self. sad , self.Angry ,self.Anxiety , self.interest ,self.Awe ,self.Disgust ,self.Enjoy , self.Romantic , self.funny , self.shame , self.Shyness, self.bored ,self.fear ,self.Grief]
        self.w.sort()
         #print(w)
        self.M = max(self.w)
          
            
           
    def browse(self):
         ", . / ; '  <> "" }{ ][ ".join(stopwords.words('english'))
         filepath = filedialog.askopenfilename ( initialdir = os.getcwd(),filetype=(("PDF File",".pdf"),("PDF File",".PDF"),("ALL File","."),("PDF File",".txt"),("PDF File",".pptx"),("PDF File",".docx")))
         #filepath=filedialog.asksaveasfilename(initialdir="C:/Users/USER/OneDrive/Desktop/ai_project/untitled15.py",filetypes=[("PDF File",".pdf"),("PDF File",".PDF"),( "ALL File","*.*" ),("PDF File","*.txt"),("PDF File",".pptx"),("PDF File",".docx")])
         file = open(filepath,'r', encoding="utf8")
         data = file.read()
         #print(data)
         lines = data.split()
         r=[ps.stem(x) for x in lines ]
         clean=str.maketrans("","", string.punctuation)
         clean2=[x.translate(clean)for x in r] 
         
         self.y=clean2
         #print(self.y)
         #print(file.readable())          

    def over_analyze(self):
        self.start()
        #new1=tk.Toplevel(window)
        #new1.geometry("400x400")
        #new1.title(" Over Analyze")
        #new1.resizable(False,False)
     
    
        if self. happy == self.M :
            outp=("Max emotion is happy = ",self.happy/self.t*100, '%')
           
            
        elif self.sad == self.M :
            outp=("Max emotion is sad = ",(self.sad/self.t)*100, '%')
           

        elif self.Angry == self.M :
            outp=("Max emotion is Angry = ", (self.Angry/self.t)*100, '%')
         
            
        elif self.Anxiety == self.M :
            outp=("Max emotion is Anxiety = ", (self.Anxiety/self.t)*100, '%')
           
        elif self.interest == self.M :
            outp=("Max emotion is interest = ", (self.interest/self.t)*100, '%')
        
        elif self.Awe== self.M :
            outp=("Max emotion is Awe = ", (self.Awe/self.t)*100, '%')
           
        elif self.Disgust == self.M :
            outp=("Max emotion is Disgust = ",(self.Disgust/self.t)*100, '%')
        
        elif self.Enjoy== self.M:
            outp=("Max emotion is Enjoy = ",(self.Enjoy/self.t)*100, '%')
            
        elif self.Romantic == self.M :
            outp=("Max emotion is Romantic = ", (self.Romantic/self.t)*100, '%')
            
            
        elif  self.funny == self.M :
            outp=(" Max emotion is funny = ",  (self.funny/self.t)*100, '%')
            
        elif self.shame == self.M :
            outp=("Max emotion is shame = ", (self.shame/self.t)*100, '%')
          
        elif self.Shyness == self.M :
            outp=("Max emotion is Shyness = ", (self.Shyness/self.t)*100, '%')
           
        elif self.bored  == self.M :
            outp=("Max emotion is bored  = ", (self.bored/self.t)*100 , '%')
            
        elif self.fear ==self. M :
            outp=("Max emotion is fear= ", (self.fear/self.t)*100, '%')
            
        elif self.Grief == self.M :
            outp=("Max emotion is Grief = ", (self.Grief/self.t)*100, '%')
           
        print(" ")   

        out=("happy = ",(self.happy/self.t)*100, '%','\n',
             
             "sad = ",(self.sad/self.t)*100, '%','\n',
      
        "Angry = ", (self.Angry/self.t)*100, '%','\n',

        "Anxiety = ", (self.Anxiety/self.t)*100, '%','\n',

        "interest = ", (self.interest/self.t)*100, '%','\n',

        "Awe = ", (self.Awe/self.t)*100, '%','\n',

        "Disgust = ",(self.Disgust/self.t)*100, '%','\n',

        "Enjoy = ",(self.Enjoy/self.t)*100, '%','\n',

        "Romantic = ", (self.Romantic/self.t)*100, '%','\n',
        
        " funny = ",  (self.funny/self.t)*100, '%','\n',
        
        "shame = ", (self.shame/self.t)*100, '%','\n',

        "Shyness = ", (self.Shyness/self.t)*100, '%','\n',
    
        "bored  = ", (self.bored/self.t)*100 , '%','\n',

        "fear= ", (self.fear/self.t)*100, '%','\n',

        "Grief = ", (self.Grief/self.t)*100, '%','\n')
        messagebox.showinfo("Over Analyze" ,outp + out)
        
        return self
    def analyze(self):    
       # print(self.y)
        self.start()
        #new=tk.Toplevel(window)
       # new.geometry("400x400")
        #new.title(" Analyze")
        #new.resizable(False,False)
        #lab=tk.Label(window,text="hbg",command=file_browse.analyze)
       
        if (((self.happy/self.t*100)>2) and ((self.Enjoy/self.t*100)>3) and ((self.funny/self.t*100)>4)):
                outp="This book is ",(self.happy/self.t)*100,"%'happy, and ",(self.Enjoy/self.t)*100,"% joyful, and ",(self.funny/self.t)*100,"%' funny, therefor, This is a Comedy Book "
                messagebox.showinfo(" Analyze", outp)
        if (((self.Awe/self.t*100)>2) and ((self.fear/self.t*100)>4) and ((self.Anxiety/self.t*100)>3)):
                outp="This book is ",(self.Awe/self.t)*100,"%'awe, and ",(self.fear/self.t)*100,"% fear, and ",(self.Anxiety/self.t)*100,"%' anxiety, therefor, This is a Horror Book"
                messagebox.showinfo(" Analyze", outp)
        if (((self.sad/self.t*100)>2) and ((self.Grief/self.t*100)>3) and ((self.shame/self.t*100)>4)):
                outp="This book is ",(self.sad/self.t)*100,"%'sad, and ",(self.Grief/self.t)*100,"% Grief, and ",(self.shame/self.t)*100,"%' shame, therefor, This is a Dramatic Book"
                messagebox.showinfo(" Analyze", outp)
        if (((self.bored/self.t*100)>2) and ((self.Angry/self.t*100)>2) and ((self.Awe/self.t*100)>1)):
                outp="This book is ",(self.bored/self.t)*100,"%'bored, and ",(self.Angry/self.t)*100,"% Angry, and ",(self.Awe/self.t)*100,"%' Awe, therefor, This is a Politics Book"
                messagebox.showinfo(" Analyze", outp)
        if (((self.happy/self.t*100)>1) and ((self.interest/self.t*100)>2) and ((self.Romantic/self.t*100)>5) and ((self.Enjoy/self.t*100)>1)):
                outp="This book is ",(self.happy/self.t)*100,"%'happy, and ",(self.Romantic/self.t)*100,"% Romantic, and ",(self.interest/self.t)*100,"%' interest',and", (self.Enjoy/self.t)*100,"%' Enjoy' ,therefor, This is a Romantic Book"
                messagebox.showinfo(" Analyze", outp)
        if (((self.happy/self.t*100)>1) and ((self.funny/self.t*100)>3) and ((self.Romantic/self.t*100)>4) and ((self.Enjoy/self.t*100)>1)):
                outp="This book is ",(self.happy/self.t)*100,"%'happy, and ",(self.Romantic/self.t)*100,"% Romantic, and ",(self.funny/self.t)*100,"%' funny',and", (self.Enjoy/self.t)*100,"%' Enjoy' ,therefor, This is a (Rom Com) Romantic Comedy Book"
                messagebox.showinfo(" Analyze", outp)

        return self
        
m = file_browse()
 
window=tk.Tk()
window.geometry("800x800")
window['background']='#B6D3DA' 
#EAE0E0
window.title("Book Classification")

te=tk.Label(window,text="Now you can know the genre of the book ", font=("Inria Serif",24,"bold"),bg='#B6D3DA' )
te.pack(side = tk.TOP)
#bt=tk.Button(window, text="  Browse a text file ", font=("Inria Serif",20,"bold"),command=m.browse,bg="#FFFFFF",fg='#C2B7B7',height=1,width=15)
#bt.pack(side=tk.TOP,padx=5,pady=60)
pathh = tk.Entry(window,text="  Browse a text file ")
pathh.pack(side=tk.TOP, expand=False, fill="y", padx=2.5 ,pady=10)

btn=tk.Button(window, text="Browse ", font=("Inria Serif",16,"bold"),command=m.browse,bg="#D4B79D",height=1,width=6)
btn.pack(side=tk.TOP,padx=5,pady=13)

bt1=tk.Button(window, text="Analyze", font=("Inria Serif",16,"bold"),command=m.analyze,bg="#D4B79D",height=1,width=6)
bt1.pack(side=tk.RIGHT,padx=50,pady=20)

bt2=tk.Button(window, text="Over Analyze", font=("Inria Serif",16,"bold"),command=m.over_analyze,bg="#D4B79D",height=1,width=11)
bt2.pack(side=tk.LEFT,padx=50,pady=20)

bt3=tk.Button(window, text="Exit", font=("Inria Seri",16,"bold"),command=window.destroy,bg="#D4B79D",height=1,width=6)
bt3.pack(side=tk.BOTTOM,padx=5,pady=30)

window.mainloop()