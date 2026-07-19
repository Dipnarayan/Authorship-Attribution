import sys
import os
import glob
import pickle

authors=[]
author_set_list=[]
author_key_list=[]
author_voc_lvl=[]
takeClosest = lambda num,collection:min(collection,key=lambda x:abs(x-num))


if sys.argv[1]=="-train":
	#author=str(sys.argv[2])
	authors=glob.glob("train/*")
	#files=str(sys.argv[3]).split(",")
	for e_auth in authors:
		files=glob.glob("train/"+e_auth.split("\\")[1]+"/*.txt")
		print(e_auth.split("\\")[1])
		for file in files:
			os.system("nlp.exe "+file+" "+e_auth.split("\\")[1]+" "+str(sys.argv[2]))
	os.system("csv_f.exe")
	os.system("process.exe")
elif sys.argv[1]=="-test":
	#print(len(sys.argv))
	data=''
	authors=glob.glob("test/*")
	#files=str(sys.argv[3]).split(",")
	for e_auth in authors:
		files=glob.glob("test/"+e_auth.split("\\")[1]+"/*.txt")
		print(e_auth.split("\\")[1])
		os.system("echo ************************ >> result.txt")
		os.system("echo "+e_auth.split("\\")[1]+" >> result.txt")
		os.system("echo ************************ >> result.txt")
		for file in files:
			with open(file) as f:
				data=f.read()
			with open("target.txt","w") as f:
				f.write(data)
			os.system("del tar.FSET")
			os.system("del tar.KSET")
			os.system("del tar_csvr_test.csvr")
			os.system("del tar.STORY_TEMP")
			os.system("nlpftest.exe target.txt tar")
			os.system("trfortest.exe tar")
			os.system("echo ======================== >> result.txt")
			os.system("out.exe tar >> result.txt")
			os.system("echo ======================== >> result.txt")