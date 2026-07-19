import sys
import os
import glob
import pickle
import numpy as np
import numpy as np
import matplotlib.pyplot as plt
import csv
#from scipy.spatial import distance
#from scipy import stats
import math
#from sklearn.feature_extraction.text import TfidfVectorizer


filename='csvr.csvr'
filename_t='csvr_test.csvr'

auth_no_of_words=[]
used=set()
csvrn=[]
csvrn_t=[]
with open(filename, 'rb') as fp:
	csvrn=pickle.load(fp)

with open(str(sys.argv[1])+"_"+filename_t, 'rb') as fp:
	csvrn_t=pickle.load(fp)

csvr_def=[]
with open('csvr_def.csvr', 'rb') as fp:
	csvr_def=pickle.load(fp)

#print(csvrn_t)
csvrn_n=csvrn[0::2]
csvrn_n_t=csvrn_t[0]


res_vec=[]

unique = [x for x in csvrn_n if x not in used and (used.add(x) or True)]

csvrn_n_pos=[]
for unique_ele in unique:
	indices = [i for i, x in enumerate(csvrn) if x == unique_ele]
	csvrn_n_pos.append(indices)

#print(len(csvr_def))
temp=[]
for csvr_def_ele in range(len(csvr_def)):
	csv_data=''
	auth_no_of_words=[]
	for e_auth in range(len(csvrn_n_pos)):
		auth_no_of_words.append(unique[e_auth])
		temp=[]
		for pos in csvrn_n_pos[e_auth]:
			temp.append(csvrn[pos+1][csvr_def_ele])
		auth_no_of_words.append(temp)

	auth_name=auth_no_of_words[0::2]
	auth_data=auth_no_of_words[1::2]

	temp=[]
	#print(auth_data)
	for auth_ind in range(len(auth_name)):
		try:
			temp.append(abs(auth_data[auth_ind][csvr_def_ele]-csvrn_n_t[csvr_def_ele]))
		except:
			temp.append(9999) # Forbidden Data
	min_val=min(temp)
	indices = [i for i, x in enumerate(temp) if x == min_val]
	temp=[]
	for i in indices:
		temp.append(auth_name[i])
	#dist1 = distance.cdist(auth_data[csvr_def_ele], csvrn_n_t[csvr_def_ele], 'euclidean')
	res_vec.append(csvr_def[csvr_def_ele])
	res_vec.append(temp)

res_vec=res_vec[1::2]
temp=[]
for ele in res_vec:
	#print(ele)
	for ele1 in ele:
		if ele1 not in temp:
			temp.append(ele1)
			temp.append(1)
		else:
			temp[temp.index(ele1)+1]+=1

auth_final=temp[0::2]
auth_vec=temp[1::2]

indices = [i for i, x in enumerate(auth_vec) if x == max(auth_vec)]
if len(indices)>1:
	print('Probably the author is among the followings: ')
	for i in indices:
		print(auth_final[i],end=',')
	print('\n')
else:
	print('Probably the author is ',end='')
	print(auth_final[indices[0]])


def check(point_x,point_y,x_min,x_max,y_min,y_max):
	if point_x>=x_min and point_x<=x_max:
		if point_y>=y_min and point_y<=y_max:
			return 1
		else:
			return 0

def area(x_min,x_max,y_min,y_max):
	len_x=abs(x_max-x_min)
	len_y=abs(y_max-y_min)
	return (len_x*len_y)

#os.system("nlp.py target.txt target")
#os.system("trfortest.py")

svm_test_data=[]
svm_train_data=[]


with open("auth_svm_test_data.db", 'rb') as fp:
	svm_train_data=pickle.load(fp)
with open("auth_svm_train_test_data.db", 'rb') as fp:
	svm_test_data=pickle.load(fp)

authors=svm_train_data[0::2]
trained_data=svm_train_data[1::2]
temp=[]
auth_euc_dis=[]
auth_euc_dis_par=[]


no_of_words=svm_test_data[1][0][0]
no_of_sh_words=svm_test_data[1][0][1]

auth_plot1=[]
auth_plot1_bound=[]
plot1=[]
for each_auth_data in trained_data:
	for auth_data in each_auth_data:
		temp=[]
		temp.append(auth_data[0])
		temp.append(auth_data[1])
		plot1.append(temp)
	plot1_x_min=min([i[0] for i in plot1])
	plot1_x_max=max([i[0] for i in plot1])
	plot1_y_min=min([i[1] for i in plot1])
	plot1_y_max=max([i[1] for i in plot1])
	temp=[]
	'''
	temp.append([plot1_x_min,plot1_y_max])
	temp.append([plot1_x_min,plot1_y_min])
	temp.append([plot1_x_max,plot1_y_min])
	temp.append([plot1_x_max,plot1_y_max])
	'''
	temp.append([plot1_x_min,plot1_x_max,plot1_y_min,plot1_y_max])
	auth_plot1.append(temp)



prob_plot1=[]
for plot1 in auth_plot1:
	if check(no_of_words,no_of_sh_words,plot1[0][0],plot1[0][1],plot1[0][2],plot1[0][3]):
		prob_plot1.append(area(plot1[0][0],plot1[0][1],plot1[0][2],plot1[0][3]))

#print(prob_plot1)
indices = [i for i, x in enumerate(prob_plot1) if x == min(prob_plot1)]

if len(indices)>1:
	print('Probably the author is among the followings: ')
	for i in indices:
		print(authors[i],end=',')
	print('\n')
else:
	if len(indices)==0:
		print('Probably the author is not among those which I know')
	else:
		print('Probably the author is ',end='')
		print(authors[indices[0]])
'''
story=[]
tar_story=[]
similarity=[]
similarity_report=[]
files=glob.glob("*.STORY")
for stories in files:
	with open(stories, 'rb') as fp:
		story.append(pickle.load(fp))

with open('tar.STORY_TEMP', 'rb') as fp:
	tar_story=pickle.load(fp)

temp1=[]
tar_story=tar_story[0]
#print(len(tar_story)) # COnditional Probability respect to length of the story
vect = TfidfVectorizer(min_df=1)
for st_ind in range(len(story)):
	similarity_report.append(authors[st_ind])
	for stories in story[st_ind]:
		tfidf = vect.fit_transform([stories[0],tar_story])
		similarity=(tfidf * tfidf.T).A
		temp1.append(similarity[0,1])
	similarity_report.append(sum(temp1)/len(temp1))
	temp1=[]

print(similarity_report)
similarity_report=similarity_report[similarity_report.index(min(similarity_report[1::2]))-1]
print(similarity_report)
'''