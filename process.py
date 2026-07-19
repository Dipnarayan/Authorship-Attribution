import sys
import os
import glob
import pickle
import numpy as np
import numpy as np
import matplotlib.pyplot as plt
import csv

authors=[]
author_set_list=[]
author_key_list=[]
feature_set=[]

author_trained=[]
author_svm_data=[]
svm_test_data=[]

feature_set.append("no_of_words")
feature_set.append("no_of_emotion")
feature_set.append("no_of_punctuation")
feature_set.append("word_avg_len_list")
feature_set.append("sen_avg_len_val")
feature_set.append("no_of_form_inform")
feature_set.append("no_of_email")
feature_set.append("no_of_call_numbers")
feature_set.append("no_of_characters")
feature_set.append("no_of_alpha_characters")
feature_set.append("no_of_digits")
feature_set.append("freq_function_words_det")
feature_set.append("no_of_short_words")
feature_set.append("no_of_social_words")
feature_set.append("no_of_emoticon")
feature_set.append("once_occurring_words")
feature_set.append("twice_occurring_words")
feature_set.append("voc_rich_list")
feature_set.append("voc_rich_lvl")
feature_set.append("freq_word_hist_det")
feature_set.append("keywords_list")
feature_set.append("freq_word_hist")
feature_set.append("word_time_det")
feature_set.append("vowel_freq")
feature_set.append("no_of_indent")
feature_set.append("goal_mined_list")
feature_set.append("no_of_para1")
feature_set.append("no_of_para2")

author_set=glob.glob("*.fset")
author_key_set=glob.glob("*.kset")
for ele in author_set:
	authors.append(ele.split(".")[0])

author_list=[]
for auth_det in author_set:
	if auth_det.split(".")[0]!="tar":
		author_list.append(auth_det.split(".")[0])

print(author_list)
for fsets in author_set:
	with open(fsets, 'rb') as fp:
		author_set_list.append(pickle.load(fp))
for ksets in author_key_set:
	with open(ksets, 'rb') as fp:
		author_key_list.append(pickle.load(fp))

#author_list=str(sys.argv[1]).split(",")


colors=["red","green","blue"]
auth_emotion=[]
trained_list=[]
graph_data=[]

for auth in range(len(author_list)):
	tar_author=authors.index(author_list[auth])
	fset=author_set_list[tar_author]
	kset=author_key_list[tar_author]

	#print(fset[0])
	for ind in range(len(fset)):
		fdata=fset[ind][1::2]
		word_count=fdata[0][1::2]
		avg_word_len=0
		for ele in word_count:
			avg_word_len+=sum(ele)
		avg_word_len/=len(word_count)
		#print(avg_word_len)

		emotion_vector_name=["fear","anger","sadness","stronger","joy","disgust","surprise","nothing"]
		emotion_vec_val=[0,0,0,0,0,0,0,0]
		emotion_count=fdata[1][0::2]
		temp=[]
		for ele in emotion_count:
			for ele1 in set(ele):
				temp.append(ele1)

		for ele in temp:
			try:
				emotion_vec_val[emotion_vector_name.index(ele)]+=1
			except:
				pass

		#print(author_list[auth]+"=>"+emotion_vector_name[emotion_vec_val.index(max(emotion_vec_val))])
		auth_emotion.append(emotion_vector_name[emotion_vec_val.index(max(emotion_vec_val))])
		formality_count=sum(fdata[5][2::4])/len(word_count)
		informality_count=sum(fdata[5][3::4])/len(word_count)
		character_count=sum(fdata[8])/len(word_count)
		#freq_function_words
		short_word=sum(fdata[12][2::3])/len(word_count)
		social_word=sum(fdata[13][2::3])/len(word_count)
		#emoticon_count
		'''
		plt.figure(auth).suptitle(author_list[auth]+" avg_word_len vs short_word", fontsize=8)
		plt.scatter(avg_word_len, short_word, s=18, c=colors[auth], alpha=0.5)
		plt.xlabel('avg_word_len', fontsize=10)
		plt.ylabel('short_word', fontsize=10)

		plt.figure(auth+100).suptitle(author_list[auth]+" avg_word_len vs social_word", fontsize=8)
		plt.scatter(avg_word_len, social_word, s=18, c=colors[auth], alpha=0.5)
		plt.xlabel('avg_word_len', fontsize=10)
		plt.ylabel('social_word', fontsize=10)

		plt.figure(auth+200).suptitle(author_list[auth]+" avg_word_len vs character_count", fontsize=8)
		plt.scatter(avg_word_len, character_count, s=18, c=colors[auth], alpha=0.5)
		plt.xlabel('avg_word_len', fontsize=10)
		plt.ylabel('character_count', fontsize=10)

		plt.figure(auth+300).suptitle(author_list[auth]+" avg_word_len vs formality_count", fontsize=8)
		plt.scatter(avg_word_len, formality_count, s=18, c=colors[auth], alpha=0.5)
		plt.xlabel('avg_word_len', fontsize=10)
		plt.ylabel('formality_count', fontsize=10)

		plt.figure(auth+400).suptitle(author_list[auth]+" avg_word_len vs informality_count", fontsize=8)
		plt.scatter(avg_word_len, informality_count, s=18, c=colors[auth], alpha=0.5)
		plt.xlabel('avg_word_len', fontsize=10)
		plt.ylabel('informality_count', fontsize=10)

		plt.figure(auth+500).suptitle(author_list[auth]+" formality_count vs informality_count", fontsize=8)
		plt.scatter(formality_count, informality_count, s=18, c=colors[auth], alpha=0.5)
		plt.xlabel('formality_count', fontsize=10)
		plt.ylabel('informality_count', fontsize=10)
		'''
		#hyperplane and scan feature and for each document
		#Dense corpus
		graph_data.append(avg_word_len)
		graph_data.append(short_word)

		graph_data.append(avg_word_len)
		graph_data.append(social_word)

		graph_data.append(character_count)
		graph_data.append(formality_count)

		graph_data.append(avg_word_len)
		graph_data.append(formality_count)

		graph_data.append(avg_word_len)
		graph_data.append(informality_count)

		graph_data.append(avg_word_len)
		graph_data.append(informality_count)
		# weight will be multiplied depend upon the euclidean distance and angle will be taken in respect of horz axis.

		trained_list.append(avg_word_len)
		trained_list.append(formality_count)
		trained_list.append(informality_count)
		trained_list.append(character_count)
		trained_list.append(short_word)
		trained_list.append(social_word)

		svm_test_data.append(graph_data)
		graph_data=[]

	author_svm_data.append(author_list[auth])
	author_svm_data.append(svm_test_data)
	svm_test_data=[]

	temp=[]
	for ele in set(auth_emotion):
		temp.append(ele)
	emotion_vec_val=[0,0,0,0,0,0,0,0]
	for ele in temp:
		try:
			emotion_vec_val[emotion_vector_name.index(ele)]+=1
		except:
			pass
	#print(emotion_vector_name[emotion_vec_val.index(max(emotion_vec_val))])
	temp_Val=-1
	for val in range(len(emotion_vec_val)):
		if emotion_vec_val[val]>temp_Val and emotion_vector_name[val]!="nothing" and emotion_vector_name[val]!="unknown":
			temp_Val=emotion_vec_val[val]
			e_ind=val
	if temp_Val==-1:
		trained_list.append("nothing")
	else:
		trained_list.append(emotion_vector_name[e_ind])
		#trained_list.append(emotion_vector_name[emotion_vec_val.index(max(emotion_vec_val))])

	try:
		author_trained[author_trained.index(author_list[auth])+1].append(trained_list)
		trained_list=[]
	except:
		author_trained.append(author_list[auth])
		author_trained.append(trained_list)
		trained_list=[]
	auth_emotion=[]

#print(author_trained)

with open("trained_data.db",'wb') as fp:
	pickle.dump(author_trained,fp)


with open("auth_svm_test_data.db",'wb') as fp:
	pickle.dump(author_svm_data,fp)
	
#plt.show()

'''
with open('visualize.csv', 'r') as readFile:
	reader = csv.reader(readFile)
	lines = list(reader)
'''
#lines[2] = row
'''
with open('people.csv', 'w') as writeFile:
    writer = csv.writer(writeFile)
    writer.writerows(lines)
'''
#readFile.close()
#writeFile.close()