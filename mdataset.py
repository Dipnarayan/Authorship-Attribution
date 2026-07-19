import sys
import os
import glob
import random 
from operator import itemgetter
import itertools
import re
import math

authors=glob.glob(str(sys.argv[1])+"/*")

train_size=int(str(sys.argv[2]).split(":")[0])
test_size=int(str(sys.argv[2]).split(":")[1])

os.system("echo Y | rmdir /s train")
os.system("md train")
os.system("echo Y | rmdir /s test")
os.system("md test")

for auth in authors:
	print(os.path.basename(auth))
	files=glob.glob(auth+"/*.txt")
	train_no=math.floor(len(files)*(train_size/(train_size+test_size)))
	random.shuffle(files)
	tr_ind=files[0:train_no]
	te_ind=files[train_no:]
	os.system("md test\\"+os.path.basename(auth))
	os.system("md train\\"+os.path.basename(auth))
	for file in tr_ind:
		with open(file) as f1:
			data=f1.read()
			with open("train\\"+os.path.basename(auth)+"\\"+os.path.basename(file),"w") as f:
				f.write(data)
	for file in te_ind:
		with open(file) as f1:
			data=f1.read()
			with open("test\\"+os.path.basename(auth)+"\\"+os.path.basename(file),"w") as f:
				f.write(data)


'''
random.shuffle(m_g_ind)
random.shuffle(f_g_ind)
male_train_no=math.floor(no_of_male*(train_size/(train_size+test_size)))
female_train_no=math.floor(no_of_female*(train_size/(train_size+test_size)))
male_test_no=no_of_male-male_train_no
female_test_no=no_of_female-female_train_no
male_tr_ind=m_g_ind[0:male_train_no]
male_te_ind=m_g_ind[male_train_no:]
female_tr_ind=f_g_ind[0:female_train_no]
female_te_ind=f_g_ind[female_train_no:]
'''