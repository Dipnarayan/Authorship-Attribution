__author__ = 'Dipnarayan Das'
__copyright__ = "All Rights Reserved"
__credits__ = ["Dipnarayan Das"]
__license__ = "GPL"
__version__ = "0.0.1"
__maintainer__ = "Dipnarayan Das"
__email__ = "dipnarayan.das35@gmail.com"
__status__ = "Beta Version"


import os
import sys
import tkinter as tk
from tkinter import Tk as ThemedTk
from tkinter import ttk
from tkinter import filedialog
import tkinter.messagebox as msg
from tkinter import END,CENTER
from ttkthemes import ThemedTk, THEMES
from ttkwidgets import ScaleEntry
from ttkwidgets.autocomplete import AutocompleteCombobox
from PIL import Image
import threading
from threading import Timer
from tkinter import messagebox
from tkinter import simpledialog
import psutil
import glob

mylist=0
scrollbar=0
fpath=""
os.chdir(os.getcwd())
features=[]
all_features=[]

all_features.append("no_of_words")
all_features.append("no_of_emotion")
all_features.append("no_of_punctuation")
all_features.append("word_avg_len_list")
all_features.append("sen_avg_len_val")
all_features.append("no_of_formal")
all_features.append("no_of_informal")
all_features.append("no_of_email")
all_features.append("no_of_call_numbers")
all_features.append("no_of_characters")
all_features.append("no_of_digits")
all_features.append("freq_function_words_det")
all_features.append("no_of_short_words")
all_features.append("no_of_social_words")
all_features.append("vowel_freq")
all_features.append("no_of_indent")
all_features.append("no_of_punctuation_stop")
all_features.append("no_of_punctuation_comma")
all_features.append("no_of_punctuation_semicolon")
all_features.append("no_of_punctuation_colon")
all_features.append("no_of_punctuation_exclamation")
all_features.append("no_of_punctuation_question")
all_features.append("no_of_punctuation_single_quote")
all_features.append("no_of_punctuation_double_quote")
all_features.append("no_of_punctuation_hypen")
all_features.append("sen_avg_len_val_word")
all_features.append("once_occurring_words")
all_features.append("twice_occurring_words")
all_features.append("no_short_sen")
all_features.append("no_med_sen")
all_features.append("no_long_sen")
all_features.append("no_w_len_short")
all_features.append("no_w_len_med")
all_features.append("no_w_len_long")

class Example(ThemedTk):
    """
    Example that is used to create screenshots for new themes.
    """

    def ratio(self):
    	global port
    	global fpath
    	port = simpledialog.askstring("Input Ratio","Train:Test",parent=example)
    	self.directory = filedialog.askdirectory()
    	fpath=self.directory
    	print(self.directory)
    	print(port)

    def mdataset(self):
    	global mylist
    	global scrollbar
    	mylist.insert(END, 'Dataset Processing Started')
    	scrollbar.config( command = mylist.yview )
    	timer = threading.Timer(0.05, self.startmd)
    	timer.start()

    def startmd(self):
    	global mylist
    	global scrollbar
    	global port
    	global fpath
    	os.system("mdataset.exe \""+fpath+"\" "+str(port))
    	mylist.insert(END, 'Dataset Processing Ended')
    	scrollbar.config( command = mylist.yview )

    def start_training(self):
    	global mylist
    	global scrollbar
    	timer = threading.Timer(0.05, self.train)
    	timer.start()
    	mylist.insert(END, 'Training Started')
    	scrollbar.config( command = mylist.yview )

    def start_testing(self):
    	global mylist
    	global scrollbar
    	timer = threading.Timer(0.05, self.test)
    	timer.start()
    	mylist.insert(END, 'Testing Started')
    	scrollbar.config( command = mylist.yview )

    def train(self):
    	global mylist
    	global scrollbar
    	global features
    	fe_data=""
    	for fe in features:
    		fe_data+=fe+","
    	print("train")
    	os.system("nothread.exe -train "+fe_data)
    	with open("train_features.txt","w") as f:
    		f.write(fe_data)
    	mylist.insert(END, 'Training Ended')
    	scrollbar.config( command = mylist.yview )

    def test(self):
    	global mylist
    	global scrollbar
    	print("test")
    	os.system("nothread.exe -test")
    	mylist.insert(END, 'Testing Ended')
    	mylist.insert(END, '======================================')
    	scrollbar.config( command = mylist.yview )
    	data=""
    	with open("result.txt") as f:
    		data=f.read()
    	for a in data.split("\n"):
                mylist.insert(END, a)

    def fadd(self):
    	global features
    	print(example.combo.get())
    	print("feature add")
    	features.append(example.combo.get())


    def export(self):
    	global features
    	row_len=0
    	authors=[]
    	unlock=1
    	col_data=[]
    	os.system("md csv")
    	files=glob.glob("*.csv")
    	for f1 in files:
    		data=""
    		with open(f1) as f:
    			data=f.read()
    		data1=data.split("\n")
    		t_data=[]
    		for edata1 in data1:
    			t_data+=edata1.split(",")[1:]
    		col_data.append(t_data)
    		if unlock:
    			unlock=0
    			row_len=len(data1[0].split(",")[1:])
    			for dat1 in data1:
    				authors.append(dat1.split(",")[0])
    	auth_list=[]
    	for auth in authors:
    		for r in range(row_len):
    			auth_list.append(auth)
    	col_data.append(auth_list)
    	print(col_data)
    	col_dat=""
    	for a in range(len(col_data[0])):
    		for b in range(len(col_data)):
    			col_dat+=col_data[b][a]+","
    		col_dat+="\n"
    	with open("csv/model.csv","w") as f:
    		f.write(col_dat)

    def faddall(self):
    	print("feature add all")
    	global features
    	global all_features
    	features=all_features
    '''
    def on_keyrelease(self,event):
    	print(example.combo.get())
    '''

    def reset(self):
    	files=[]
    	files.append(glob.glob("*.db"))
    	files.append(glob.glob("*.fset"))
    	files.append(glob.glob("*.kset"))
    	files.append(glob.glob("*.STORY"))
    	files.append(glob.glob("*.csvr"))
    	files.append(glob.glob("*.csv"))
    	files.append(glob.glob("*.STORY_TEMP"))
    	for f in files:
    		for fn in f:
    			os.system("del /f "+fn)

    def __init__(self):
        ThemedTk.__init__(self, themebg=True)
        global scrollbar
        global mylist
        scrollbar = tk.Scrollbar(self)
        mylist = tk.Listbox(self, yscrollcommand = scrollbar.set )
        self.menu = tk.Menu(self, tearoff=False)
        self.sub_menu = tk.Menu(self.menu, tearoff=False)
        self.sub_menu1 = tk.Menu(self.menu, tearoff=False)
        self.sub_menu2 = tk.Menu(self.menu, tearoff=False)
        #self.sub_menu.add_command(label="Author Profiling")
        self.sub_menu.add_command(label="Export", command=self.export)
        self.sub_menu.add_command(label="Reset", command=self.reset)
        self.sub_menu.add_command(label="Exit", command=self.destroy)
        self.menu.add_cascade(menu=self.sub_menu, label="File")
        self.menu.add_cascade(menu=self.sub_menu2, label="Configure")
        #self.menu.add_cascade(menu=self.sub_menu1, label="About")
        self.sub_menu2.add_command(label="Dataset Ratio", command=self.ratio)
        self.config(menu=self.menu)

        self.button1 = ttk.Button(self)
        self.button2 = ttk.Button(self)
        self.button3 = ttk.Button(self)
        self.button4 = ttk.Button(self)
        self.button5 = ttk.Button(self)
        self.combo = AutocompleteCombobox(self, completevalues=all_features)
        #self.combo.bind('<KeyRelease>', self.on_keyrelease)
        self.title('UAIS')
        self.resizable(False, False)
        self.geometry("500x214")

        self.grid_widgets()

    def grid_widgets(self):
    	sticky = {"sticky": "nswe"}
    	
    	self.button1.configure(text="Train")
    	self.button1.configure(command=self.start_training)
    	self.button1.grid(row=4, column=1, columnspan=1, **sticky)

    	self.button2.configure(text="Test")
    	self.button2.configure(command=self.start_testing)
    	self.button2.grid(row=4, column=3, columnspan=1, **sticky)

    	self.button3.configure(text="Make")
    	self.button3.configure(command=self.mdataset)
    	self.button3.grid(row=4, column=2, columnspan=1, **sticky)
    	self.combo.grid(row=3, column=1, columnspan=4, **sticky)

    	self.button4.configure(text="Add")
    	self.button4.configure(command=self.fadd)
    	self.button4.grid(row=3, column=3, columnspan=1, **sticky)

    	self.button5.configure(text="Add All")
    	self.button5.configure(command=self.faddall)
    	self.button5.grid(row=3, column=1, columnspan=1, **sticky)

    	self.combo.grid(row=3, column=2, columnspan=1, **sticky)

    	self.grid_columnconfigure(2, weight=1)
    	mylist.grid(row=2, column=1, columnspan=4, **sticky)


if __name__ == '__main__':
    example = Example()
    example.set_theme("plastik")
    example.mainloop()
