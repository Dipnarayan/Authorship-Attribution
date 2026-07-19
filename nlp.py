import sys
import os
import json
import glob
import requests
import random 
from operator import itemgetter
import pickle
import numpy
import csv
#from scipy.spatial import distance
#from scipy import stats
import math
import matplotlib.pyplot as plt

'''
row = ['2', ' Marie', ' California']

with open('people.csv', 'r') as readFile:
reader = csv.reader(readFile)
lines = list(reader)
lines[2] = row

with open('people.csv', 'w') as writeFile:
    writer = csv.writer(writeFile)
    writer.writerows(lines)

readFile.close()
writeFile.close()
'''
#os.system("color f0")
dataj={}
regj={}
data=''
target=''
lex_keys=[]
lex_names=[]
temp=''
temp1=''
temp_list=[]
grammar_list=[]
target_type=[]
grammar_list_data=[]
punctuation_list=[]
take=0
word_formality_list=[]
short_words_list=[]
emoji_list=[]
comtwo=[]
feature_set=[]
key_feature_set=[1,1,0,0,1,0,1,0,0]
k_feature_set=[]
feature_set_list=[]
kfeature_set_list=[]
'''
with open('emotion.dll') as json_file:  
    dataj = json.load(json_file)
dataj[data.split("|")[i+com]].append({'emotions':emotions[choose]})
'''
def find(str, ch):
    for i, ltr in enumerate(str):
        if ltr == ch:
            yield i

def second_largest(numbers):
    count = 0
    m1 = m2 = float('-inf')
    for x in numbers:
        count += 1
        if x > m2:
            if x >= m1:
                m1, m2 = x, m1            
            else:
                m2 = x
    return m2 if count >= 2 else None

with open('database/wordinfo.dll') as json_file:  
    dataj = json.load(json_file)
    try:
        print('Sentiment Initialized')
        #print(data[sys.argv[2]][0]['emotions'])
    except:
        print("Sentiment Initialization Failed")
        sys.exit()

with open('database/region.dll') as json_file:  
    regj = json.load(json_file)
    try:
        print('Region Initialized')
        #print(data[sys.argv[2]][0]['emotions'])
    except:
        print("Region Initialization Failed")
        sys.exit()

with open("database/comtwo.txt") as f:
	temp=f.read()
comtwo=temp.split(",")
prev_predict=comtwo[0].split("-")[0]
next_predict=comtwo[0].split("*")[1]
with open("database/comthree.txt") as f:
	temp=f.read()
comthree=temp.split(",")
with open("database/sh_words.txt") as f:
	temp=f.read()
short_words_list=temp.split("\n\n")
with open("database/social_words.txt") as f:
	temp=f.read()
social_words_list=temp.split("\n")
#print(short_words_list)
'''
with open("database/emoji.txt") as f:
	temp=f.read()
emoji_list=temp.split("\n")
'''
with open("database/emoticon_text.txt") as f:
	temp=f.read()
emoti_words_list=temp.split("\n")
with open("database/word_formality.txt") as f:
	temp=f.read()
word_formality_list=temp.split("\n")
with open(str(sys.argv[1])) as f:
	target=f.read()
with open("database/punct.txt") as f:
	temp=f.read()
punctuation_list=temp.split("\n")
with open("database/lex_keys.txt") as f:
	temp=f.read()
lex_keys=temp.split("%")
with open("database/lex_names.txt") as f:
	temp=f.read()
lex_names=temp.split(",")
with open("database/grammar.txt") as f:
	temp=f.read()
grammar_list=temp.split(",")
for data in grammar_list:
	with open("database\\"+data+".txt") as f:
		temp1=f.read()
	exec(data+"="+str(temp1.split("|")))
	exec("grammar_list_data.append("+data+")")

lexc=0
for lex in lex_names:
	length=len(list(find(data,lex_keys[lexc])))
	exec(lex+"_list="+str(list(find(data,lex_keys[lexc]))))
	exec(lex+"_len="+str(length))
	lexc+=1

exec("sentences="+str(target.split(".")))
exec("sentence_par=[]")
for sen in sentences:
	exec("sentence_par.append("+str(sen.split(" "))+")")
#print(sentence_par)
temp_list=[]
unlock=1
for sen in range(len(sentence_par)-1):
	for sen_par in sentence_par[sen]:
		unlock=1
		for gram in range(len(grammar_list)):
			if unlock:
				if sen_par.lower() in grammar_list_data[gram] and len(sen_par)==len(grammar_list_data[gram][grammar_list_data[gram].index(sen_par.lower())]):
					temp_list.append(sen_par+"->"+grammar_list[gram])
					#print(sen_par+"->"+grammar_list[gram])
					unlock=0
		if unlock:
			temp_list.append(sen_par+"->"+"unknown")
	target_type.append(temp_list)
	temp_list=[]
#print(target_type)
#r = requests.get(url = "http://127.0.0.1:8080/algo.dyn")#?v="+str(random.choice([1, 4, 8, 10, 3])))
#exec(r.content.decode())
'''
with open('emotion.dll','w') as outfile:  
    json.dump(dataj, outfile)
'''
no_of_words=[]
no_of_emotion=[]
no_of_punctuation=[]
word_avg_len_list=[]
sen_avg_len_val=0
temp_name=[]
temp_val=[]
def sentiment_detect(sen):
	global temp_name
	global temp_val
	#print(sen)
	for word in sen:
		try:
			if dataj[word][0]['emotions'] not in temp_name:
				temp_name.append(dataj[word][0]['emotions'])
				temp_val.append(1)
			else:
				#print('triggered')
				temp_val[temp_name.index(dataj[word][0]['emotions'])]+=1
		except:
			if "unknown" not in temp_name:
				temp_name.append("unknown")
				temp_val.append(1)
			else:
				temp_val[temp_name.index("unknown")]+=1
	no_of_emotion.append(temp_name)
	no_of_emotion.append(temp_val)
	temp_name=[]
	temp_val=[]

no_of_form_inform=[]
def word_formality_detect(sen):
	form_count=0
	inform_count=0
	global temp_name
	global temp_val
	#print(sen)
	for word in sen:
		for e_w_f in word_formality_list:
			if e_w_f in word:
				temp_name.append(word)
				temp_val.append('informal')
				inform_count+=1
				break
			else:
				#print('triggered')
				temp_name.append(word)
				temp_val.append('formal')
				form_count+=1
				break
	no_of_form_inform.append(temp_name)
	no_of_form_inform.append(temp_val)
	no_of_form_inform.append(form_count)
	no_of_form_inform.append(inform_count)
	temp_name=[]
	temp_val=[]

def wcount(sen):
	global temp_name
	global temp_val
	#print(sen)
	for word in sen:
		if word not in temp_name:
			temp_name.append(word)
			temp_val.append(1)
		else:
			#print('triggered')
			temp_val.append(0)
			temp_val[temp_name.index(word)]=temp_val[temp_name.index(word)]+1
	no_of_words.append(temp_name)
	no_of_words.append(temp_val)
	temp_name=[]
	temp_val=[]

def punct_mark_count(sen):
	global temp_name
	global temp_val
	#print(sen)
	for word in sen:
		for punc in punctuation_list:
			punc=punc.split("($)")[0]
			if punc in word:
				#print(punc)
				if punc not in temp_name:
					temp_name.append(punc)
					temp_val.append(1)
				else:
					#print('triggered')
					temp_val.append(0)
					temp_val[temp_name.index(punc)]+=1
	temp_name.append("space")
	temp_val.append(len(sen)-1)
	no_of_punctuation.append(temp_name)
	no_of_punctuation.append(temp_val)
	temp_name=[]
	temp_val=[]

no_of_email=0
no_of_call_numbers=0
def sen_digi_info(sen):
	global no_of_email
	global no_of_call_numbers
	#print(sen)
	no_trigger=0
	no_len=0
	for word in sen:
		if "@" in word:#and ".com" in word:
			no_of_email+=1
		for ch in word:
			if no_trigger:
				if ord(ch)>=48 and ord(ch)<=57:
					no_len+=1
				else:
					no_trigger=0
			if ord(ch)==43:# "+"
				#print('triggered')
				no_trigger=1
		if no_len>=4 and no_len<=13:
			no_of_call_numbers+=1
			no_len=0


def word_avg_len(sen):
	avg_sen=0
	#print(sen)
	for word in sen:
		avg_sen+=len(word)
	val=avg_sen/len(sen)
	word_avg_len_list.append(val)

sen_lengths=[]
sen_avg_len_val_word=0
def sen_avg_len(sen):
	global sen_avg_len_val
	global sen_avg_len_val_word
	#print(sen)
	sen_lengths.append(len(sen))
	sen_avg_len_val_word+=len(sen)
	for i in sen:
		sen_avg_len_val+=len(i)

no_of_characters=[]
no_of_alpha_characters=[]
no_of_digits=[]
freq_function_words_det=[]


def freq_function_words(target):
	global temp_name
	#print(target)
	no_of_func=0
	for each_tar in target:
		word_type=each_tar.split("->")[1]
		word=each_tar.split("->")[0]
		#print(word_type)
		if word_type == "modal_verb":
			temp_name.append(word)
			no_of_func+=1
		elif word_type == "aux_verb":
			temp_name.append(word)
			no_of_func+=1
		elif word_type == "article":
			temp_name.append(word)
			no_of_func+=1
	freq_function_words_det.append(temp_name)
	freq_function_words_det.append(no_of_func)
	temp_name=[]


def char_operation(sen):
	ch_temp=0
	for c_t in sen:
		ch_temp+=len(c_t)
	no_of_characters.append(ch_temp)
	d_no=0
	al_no=0
	for word in sen:
		for ch in word:
			if ord(ch)>=48 and ord(ch)<=57:
				d_no+=1
			if ord(ch)>=65 and ord(ch)<=90 or ord(ch)>=97 and ord(ch)<=122:
				al_no+=1
	no_of_digits.append(d_no)
	no_of_alpha_characters.append(al_no)

no_of_lines=0
no_of_sen=0
no_of_para=0
paragraph_list=[]

def struct_feature(para,tar):
	no_of_lines=len(target.split("\n"))
	no_of_sen=len(tar)
	no_of_para=len(target.split(".\n\n"))
	paragraph_list=target.split(".\n\n")
	#print(no_of_para)

no_of_short_words=[]
def sh_words(sen):
	sh_word_count=0
	global temp_name
	global temp_val
	#print(sen)
	new_short_words_list=short_words_list[0::2]
	for word in sen:
		for s_w in new_short_words_list:
			if s_w in word:
				temp_name.append(word)
				temp_val.append(s_w)
				sh_word_count+=1
				break
	if len(temp_name)>0:
		no_of_short_words.append(temp_name)
		no_of_short_words.append(temp_val)
		no_of_short_words.append(sh_word_count)
	temp_name=[]
	temp_val=[]

no_of_social_words=[]
def social_words(sen):
	social_word_count=0
	global temp_name
	global temp_val
	#print(sen)
	for word in sen:
		for s_w in social_words_list:
			if s_w.split("~")[0] in word:
				temp_name.append(word)
				temp_val.append(s_w.split("~")[0])
				social_word_count+=1
				break
	if len(temp_name)>0:
		no_of_social_words.append(temp_name)
		no_of_social_words.append(temp_val)
		no_of_social_words.append(social_word_count)
	temp_name=[]
	temp_val=[]

def emoji_counter(sen):
	# Not implemented
	print(sen)

no_of_emoticon=[]
def emoticon_counter(sen):
	#print(sen)
	emoti_word_count=0
	global temp_name
	global temp_val
	for word in sen:
		for s_w in emoti_words_list:
			p_emoti_words_list=s_w.split("%~%")[0].split("%$%")
			for p_s_w in p_emoti_words_list:
				if p_s_w in word:
					temp_name.append(word)
					temp_val.append(p_s_w)
					emoti_word_count+=1
					break
	if len(temp_name)>0:
		no_of_emoticon.append(temp_name)
		no_of_emoticon.append(temp_val)
		no_of_emoticon.append(emoti_word_count)
	temp_name=[]
	temp_val=[]

once_occurring_words=[]
twice_occurring_words=[]
voc_rich_list=[]
voc_rich_lvl=0
freq_word_hist_det=[]
keywords_list=[]

def keyword_fetcher(word_freq,tar_type):
	#print(word_freq)
	max_values=[]
	min_val=1
	max_val=0
	words=word_freq[0::2]
	val=word_freq[1::2]
	#print(val)
	for datas in val:
		max_values.append(max(datas))
		for e_val in datas:
			if e_val==1:
				#print(words[val.index(datas)][datas.index(e_val)])
				w_type=tar_type[val.index(datas)][datas.index(e_val)].split("->")[1]
				if w_type=="noun" or w_type=="verb":
					keywords_list.append(words[val.index(datas)][datas.index(e_val)])


	max_val=max(max_values)
	sec_max_val=second_largest(max_values)
	for ind in range(len(val)):
		f_indices = [i for i, x in enumerate(val[ind]) if x == max_val]
		s_indices = [i for i, x in enumerate(val[ind]) if x == sec_max_val]
		if len(f_indices)<2:
			for ind_d in f_indices:
				keywords_list.append(words[ind][ind_d])
		if len(s_indices)<3:
			for ind_d in s_indices:
				keywords_list.append(words[ind][ind_d])

freq_word_len_var=[]
freq_word_var_size=[]
freq_word_hist=[]
def freq_word_hist_res_len(word_freq):
	#print(word_freq)
	global freq_word_hist
	temp_list=[]
	words=word_freq[0::2]
	val=word_freq[1::2]
	for ind in range(len(val)):
		for w_ind in range(len(words[ind])):
			#print(words[ind][w_ind])
			if len(words[ind][w_ind]) not in freq_word_var_size:
				freq_word_var_size.append(len(words[ind][w_ind]))
				freq_word_len_var.append(val[ind][w_ind])
			else:
				freq_word_len_var[freq_word_var_size.index(len(words[ind][w_ind]))]+=val[ind][w_ind]
	for ind in range(len(freq_word_var_size)):
		temp_list.append(freq_word_var_size[ind])
		temp_list.append(freq_word_len_var[ind])
		freq_word_hist.append(temp_list)
		temp_list=[]
	freq_word_hist = sorted(freq_word_hist, key=itemgetter(0))


def voc_rich_mes(word_freq):
	#print(word_freq)
	global voc_rich_list
	global voc_rich_lvl
	f_strike=1
	s_strike=2
	v_sum=0
	v_total=0
	val=word_freq[1::2]
	for datas in val:
		f_list=[i for i, x in enumerate(datas) if x == f_strike]
		s_list=[i for i, x in enumerate(datas) if x == s_strike]
		u_f_list=len(f_list)
		u_s_list=len(s_list)
		t_list=len(datas)
		#print(((u_s_list/t_list)*100))
		if ((u_f_list/t_list)*100)>80 or ((u_s_list/t_list)*100)>95:
			voc_rich_list.append(3)
		elif ((u_f_list/t_list)*100)>50 or ((u_s_list/t_list)*100)>70:
			voc_rich_list.append(2)
		elif ((u_f_list/t_list)*100)<=50 or ((u_s_list/t_list)*100)<=70:
			voc_rich_list.append(1)
	v_total=3*len(voc_rich_list)
	for val in voc_rich_list:
		v_sum+=val
	voc_rich_lvl=(v_sum/v_total)*100

word_time_det=[]
def time_measure(sen):
	global temp_name
	global temp_val
	w_time=word_time[0].split("\n")
	trig=1
	for word in sen:
		for p_w_time in w_time:
			par=p_w_time.split("-")
			if word in par:
				temp_name.append(word)
				temp_val.append(par.index(word))
				trig=0
				break
		if trig:
			temp_name.append(word)
			temp_val.append(-1)
	word_time_det.append(temp_name)
	word_time_det.append(temp_val)
	temp_name=[]
	temp_val=[]

def hist_visualize(name):
	temp_hist_data=""
	print("\n\n")
	print("                    =========================                     ")
	print("                    ╦ ╦ ┬┌─┐┌┬┐┌─┐┌─┐┬─┐┌─┐┌┬┐                     ")
	print("                    ╠═╣ │└─┐ │ │ ││ ┬├┬┘├─┤│││                     ")
	print("                    ╩ ╩ ┴└─┘ ┴ └─┘└─┘┴└─┴ ┴┴ ┴                     ")
	print("                    =========================                     ")
	print("\n\n")
	if name=="freq_word_len":
		for row in freq_word_hist:
			size=row[0]
			s_len=row[1]
			if len(str(size))==1:
				temp_hist_data+=str(size)+"  "
			elif len(str(size))==2:
				temp_hist_data+=str(size)+" "
			for val in range(s_len):
				temp_hist_data+="-"
			print(temp_hist_data)
			temp_hist_data=""

vowel_freq=[]
def vow_freq(sen):
	v_count=0
	for word in sen:
		if 'a' in word[0:1] or 'e' in word[0:1] or 'i' in word[0:1] or 'o' in word[0:1] or 'u' in word[0:1]:
			v_count+=1
	vowel_freq.append(v_count)

no_of_indent=0
def indent_count(para):
	global no_of_indent
	for sen in para:
		if '\t' in sen:
			no_of_indent+=(len(sen.split("\t"))-1)

goal_mined_list=[]
temp_reg=[]
def goal_mining(sen):
	#print(sen)
	global temp_reg
	for word in sen:
		try:
			temp_reg.append(regj[word][0]['regions'])
		except:
			temp_reg.append("unknown")
	goal_mined_list.append(temp_reg)
	temp_reg=[]

quote_trig1=0
quote_trig2=0
no_of_para1=[]
no_of_para2=[]
no_of_punct1=0
no_of_punct2=0
quote_trig1_end=0
quote_trig2_end=0
def quote_detect(sen):
	global quote_trig1
	global quote_trig2
	global no_of_punct1
	global no_of_punct2
	global quote_trig1_end
	global quote_trig2_end
	for word in sen:
		if '"' in word:
			if quote_trig1:
				quote_trig1_end=1
				quote_trig1=0
			else:
				quote_trig1=1
				no_of_para1.append("<")
		elif "'" in word:
			if quote_trig2:
				quote_trig2_end=1
				quote_trig2=0
			else:
				quote_trig2=1
				no_of_para2.append("<")
		if quote_trig1==1:
			no_of_punct1+=1
			if "\n" in word:
				no_of_para1.append(no_of_punct1)
				no_of_punct1=0
		elif quote_trig2==2:
			no_of_punct2+=1
			if "\n" in word:
				no_of_para2.append(no_of_punct2)
				no_of_punct2=0
		if quote_trig1_end:
			no_of_para1.append(no_of_punct1)
			no_of_para1.append(">")
			no_of_punct1=0
			quote_trig1_end=0
		elif quote_trig2_end:
			no_of_para1.append(no_of_punct2)
			no_of_para2.append(">")
			no_of_punct2=0
			quote_trig2_end=0

def TwoD_graph(kset,res):
	data=""
	counter=1
	for kset_ele_ind in range(len(kset)):
		if kset[kset_ele_ind]==1:
			data+="*"
		else:
			data+=" "
		if counter==res:
			print(data)
			counter=0
			data=""
		counter+=1
'''
def key_process(list_data):
	global k_feature_set
	#print(list_data)
	if list_data[0]=="voc_rich_lvl":
		k_feature_set.append(list_data[len(list_data)-1])
	elif list_data[0]=="no_of_emoticon":
		k_feature_set.append("sdsds")
'''
for sen_ind in range(len(sentence_par)-1):
	wcount(sentence_par[sen_ind])
	sentiment_detect(sentence_par[sen_ind])
	punct_mark_count(sentence_par[sen_ind])
	word_avg_len(sentence_par[sen_ind])
	sen_avg_len(sentence_par[sen_ind])
	char_operation(sentence_par[sen_ind])
	freq_function_words(target_type[sen_ind])
	sen_digi_info(sentence_par[sen_ind])
	word_formality_detect(sentence_par[sen_ind])
	sh_words(sentence_par[sen_ind])
	social_words(sentence_par[sen_ind])
	#emoji_counter(sentence_par[sen_ind])
	emoticon_counter(sentence_par[sen_ind])
	time_measure(sentence_par[sen_ind])
	vow_freq(sentence_par[sen_ind])
	goal_mining(sentence_par[sen_ind])
	quote_detect(sentence_par[sen_ind])


sen_avg_len_val=sen_avg_len_val/(len(sentence_par)-1)
sen_avg_len_val_word=sen_avg_len_val_word/(len(sentence_par)-1)
struct_feature(sentences,target_type)
indent_count(sentences)
keyword_fetcher(no_of_words,target_type)
freq_word_hist_res_len(no_of_words)
voc_rich_mes(no_of_words)

c=2
for ele_w in range(len(no_of_words[0::2])):
	for word in range(len(no_of_words[0::2][ele_w])):
		for ele_w1 in no_of_words[0::2]:
			if no_of_words[0::2][ele_w][word] in ele_w1:
				c-=1
		if c:
			if no_of_words[1::2][ele_w][word]==1:
				once_occurring_words.append(no_of_words[0::2][ele_w][word])
		c=2


c=3
for ele_w in range(len(no_of_words[0::2])):
	for word in range(len(no_of_words[0::2][ele_w])):
		for ele_w1 in no_of_words[0::2]:
			if no_of_words[0::2][ele_w][word] in ele_w1:
				c-=1
		if c:
			if no_of_words[1::2][ele_w][word]==2:
				twice_occurring_words.append(no_of_words[0::2][ele_w][word])
		c=3

no_of_punctuation_stop=0
no_of_punctuation_comma=0
no_of_punctuation_semicolon=0
no_of_punctuation_colon=0
no_of_punctuation_exclamation=0
no_of_punctuation_question=0
no_of_punctuation_single_quote=0
no_of_punctuation_double_quote=0
no_of_punctuation_hypen=0

for punct in range(len(no_of_punctuation[0::2])):
	for m in range(len(no_of_punctuation[0::2][punct])):
		if no_of_punctuation[0::2][punct][m]=='.':
			no_of_punctuation_stop+=no_of_punctuation[1::2][punct][m] # Obsolete
		elif no_of_punctuation[0::2][punct][m]==',':
			no_of_punctuation_comma+=no_of_punctuation[1::2][punct][m]
		elif no_of_punctuation[0::2][punct][m]==';':
			no_of_punctuation_semicolon+=no_of_punctuation[1::2][punct][m]
		elif no_of_punctuation[0::2][punct][m]==':':
			no_of_punctuation_colon+=no_of_punctuation[1::2][punct][m]
		elif no_of_punctuation[0::2][punct][m]=='!':
			no_of_punctuation_exclamation+=no_of_punctuation[1::2][punct][m]
		elif no_of_punctuation[0::2][punct][m]=='?':
			no_of_punctuation_question+=no_of_punctuation[1::2][punct][m]
		elif no_of_punctuation[0::2][punct][m]=='\'':
			no_of_punctuation_single_quote+=no_of_punctuation[1::2][punct][m]
		elif no_of_punctuation[0::2][punct][m]=='"':
			no_of_punctuation_double_quote+=no_of_punctuation[1::2][punct][m]
		elif no_of_punctuation[0::2][punct][m]=='-':
			no_of_punctuation_hypen+=no_of_punctuation[1::2][punct][m]

no_of_punctuation_stop=target.count('.')
#print(no_of_punctuation_stop)
no_w_len_short=0
no_w_len_med=0
no_w_len_long=0

w_len=0
for word_len in range(len(freq_word_hist)):
	if freq_word_hist[word_len][w_len]<4:
		no_w_len_short+=freq_word_hist[word_len][w_len+1]
	elif freq_word_hist[word_len][w_len]>=4 and freq_word_hist[word_len][w_len]<=12:
		no_w_len_med+=freq_word_hist[word_len][w_len+1]
	elif freq_word_hist[word_len][w_len]>12:
		no_w_len_long+=freq_word_hist[word_len][w_len+1]

no_short_sen = len([i for i, x in enumerate(sen_lengths) if x < 6])
no_med_sen = len([i for i, x in enumerate(sen_lengths) if x >=6 and x<=15])
no_long_sen = len([i for i, x in enumerate(sen_lengths) if x >15])

feature_data=str(sys.argv[3]).split(",")
csvr=[]
temp_csvr=[]
nword=0
for ele_w in no_of_words[1::2]:
	nword+=sum(ele_w)
if "no_of_words" in feature_data:
	temp_csvr.append(nword)
nword=0
for ele_w in no_of_emotion[1::2]:
	nword+=sum(ele_w)
if "no_of_emotion" in feature_data:
	temp_csvr.append(nword)
nword=0
for ele_w in no_of_punctuation[1::2]:
	nword+=sum(ele_w)
if "no_of_punctuation" in feature_data:
	temp_csvr.append(nword)
if "word_avg_len_list" in feature_data:
	temp_csvr.append((sum(word_avg_len_list)/len(word_avg_len_list)))
if "sen_avg_len_val" in feature_data:
	temp_csvr.append(sen_avg_len_val) #character
if "no_of_formal" in feature_data:
	temp_csvr.append(sum(no_of_form_inform[2::4]))
if "no_of_informal" in feature_data:
	temp_csvr.append(sum(no_of_form_inform[3::4]))
if "no_of_email" in feature_data:
	temp_csvr.append(no_of_email)
if "no_of_call_numbers" in feature_data:
	temp_csvr.append(no_of_call_numbers)
if "no_of_characters" in feature_data:
	temp_csvr.append(sum(no_of_characters))
if "no_of_digits" in feature_data:
	temp_csvr.append(sum(no_of_digits))
if "freq_function_words_det" in feature_data:
	temp_csvr.append(sum(freq_function_words_det[1::2]))
if "no_of_short_words" in feature_data:
	temp_csvr.append(sum(no_of_short_words[2::3]))
if "no_of_social_words" in feature_data:
	temp_csvr.append(sum(no_of_social_words[2::3]))
if "vowel_freq" in feature_data:
	temp_csvr.append(sum(vowel_freq))
if "no_of_indent" in feature_data:
	temp_csvr.append(no_of_indent)
if "no_of_punctuation_stop" in feature_data:
	temp_csvr.append(no_of_punctuation_stop)
if "no_of_punctuation_comma" in feature_data:
	temp_csvr.append(no_of_punctuation_comma)
if "no_of_punctuation_semicolon" in feature_data:
	temp_csvr.append(no_of_punctuation_semicolon)
if "no_of_punctuation_colon" in feature_data:
	temp_csvr.append(no_of_punctuation_colon)
if "no_of_punctuation_exclamation" in feature_data:
	temp_csvr.append(no_of_punctuation_exclamation)
if "no_of_punctuation_question" in feature_data:
	temp_csvr.append(no_of_punctuation_question)
if "no_of_punctuation_single_quote" in feature_data:
	temp_csvr.append(no_of_punctuation_single_quote)
if "no_of_punctuation_double_quote" in feature_data:
	temp_csvr.append(no_of_punctuation_double_quote)
if "no_of_punctuation_hypen" in feature_data:
	temp_csvr.append(no_of_punctuation_hypen)
if "sen_avg_len_val_word" in feature_data:
	temp_csvr.append(sen_avg_len_val_word)
if "once_occurring_words" in feature_data:
	temp_csvr.append(len(once_occurring_words))
if "twice_occurring_words" in feature_data:
	temp_csvr.append(len(twice_occurring_words))
if "no_short_sen" in feature_data:
	temp_csvr.append(no_short_sen)
if "no_med_sen" in feature_data:
	temp_csvr.append(no_med_sen)
if "no_long_sen" in feature_data:
	temp_csvr.append(no_long_sen)
if "no_w_len_short" in feature_data:
	temp_csvr.append(no_w_len_short)
if "no_w_len_med" in feature_data:
	temp_csvr.append(no_w_len_med)
if "no_w_len_long" in feature_data:
	temp_csvr.append(no_w_len_long)





csvr.append(str(sys.argv[2]))
csvr.append(temp_csvr)

def unique_common_items(list1, list2):
   temp=[]
   for l1 in list1:
   	for l2 in list2:
   		if l1 == l2:
   			if l1 not in temp:
   				temp.append(l1)
   return temp

target_type=sum(target_type, [])
tar_type=[]
for ele in target_type:
	tar_type.append(ele.split("->")[0])

word_occur=[]
word_name=no_of_words[0::2]
word_freq=no_of_words[1::2]
for w_list in range(len(word_name)):
	for word in range(len(word_name[w_list])):
		ind=tar_type.index(word_name[w_list][word])
		if target_type[ind].split("->")[1]=="unknown":
			if word_name[w_list][word] not in word_occur:
				word_occur.append(word_name[w_list][word])
				word_occur.append(word_freq[w_list][word])
			else:
				word_occur[word_occur.index(word_name[w_list][word])+1]+=word_freq[w_list][word]
		elif target_type[ind].split("->")[1]=="noun":
			if word_name[w_list][word] not in word_occur:
				word_occur.append(word_name[w_list][word])
				word_occur.append(word_freq[w_list][word])
			else:
				word_occur[word_occur.index(word_name[w_list][word])+1]+=word_freq[w_list][word]

w_name=word_occur[0::2]
w_val=word_occur[1::2]
w_val_max=max(w_val)
new_words=[]
for w in range(len(w_val)):
	if w_val[w]!=0 and w_val[w]!=1 and w_val[w]<w_val_max:
		temp=[]
		temp.append(w_name)
		#temp.append(w_val)
		new_words.append(temp)
		temp=[]

#optimize words
'''
filename=str(sys.argv[2])+'_linked_words.vec'
old_words=[]
optimize_words=new_words
if os.path.isfile(filename):
	with open(filename, 'rb') as fp:
	    old_words=pickle.load(fp)
	if len(old_words)>1:
		optimize_words=unique_common_items(old_words,new_words)
	with open(filename,'wb') as fp:
	    pickle.dump(optimize_words,fp)
else:
	with open(filename,'wb') as fp:
	    pickle.dump(new_words,fp)

print(optimize_words)
'''

#print(no_of_form_inform[3::4])
csvr_def=[]
for dat in range(len(feature_data)-1):
	csvr_def.append(feature_data[dat])
'''
csvr_def.append("no_of_words")
csvr_def.append("no_of_emotion")
csvr_def.append("no_of_punctuation")
csvr_def.append("word_avg_len_list")
csvr_def.append("sen_avg_len_val")
csvr_def.append("no_of_formal")
csvr_def.append("no_of_informal")
csvr_def.append("no_of_email")
csvr_def.append("no_of_call_numbers")
csvr_def.append("no_of_characters")
csvr_def.append("freq_function_words_det")
csvr_def.append("no_of_short_words")
csvr_def.append("no_of_social_words")
csvr_def.append("vowel_freq")
csvr_def.append("no_of_indent")
csvr_def.append("no_of_punctuation_stop")
csvr_def.append("no_of_punctuation_comma")
csvr_def.append("no_of_punctuation_semicolon")
csvr_def.append("no_of_punctuation_colon")
csvr_def.append("no_of_punctuation_exclamation")
csvr_def.append("no_of_punctuation_question")
csvr_def.append("no_of_punctuation_single_quote")
csvr_def.append("no_of_punctuation_double_quote")
csvr_def.append("no_of_punctuation_hypen")
csvr_def.append("sen_avg_len_val_word")
csvr_def.append("once_occurring_words")
csvr_def.append("twice_occurring_words")
csvr_def.append("no_short_sen")
csvr_def.append("no_med_sen")
csvr_def.append("no_long_sen")
csvr_def.append("no_w_len_short")
csvr_def.append("no_w_len_med")
csvr_def.append("no_w_len_long")
'''
filename='csvr_def.csvr'

with open(filename,'wb') as fp:
	pickle.dump(csvr_def,fp)

filename='csvr.csvr'

if os.path.isfile(filename):
	with open(filename, 'rb') as fp:
	    csvrp=pickle.load(fp)
	#print(csvrp)
	csvrp.append(csvr[0])
	csvrp.append(csvr[1])
	with open(filename,'wb') as fp:
	    pickle.dump(csvrp,fp)
else:
	with open(filename,'wb') as fp:
	    pickle.dump(csvr,fp)


stories=[]
story=[]
filename=str(sys.argv[2])+'.STORY'
story.append(target)
if os.path.isfile(filename):
	with open(filename, 'rb') as fp:
	    stories=pickle.load(fp)
	stories.append(story)
	with open(filename,'wb') as fp:
	    pickle.dump(stories,fp)
else:
	with open(filename,'wb') as fp:
	    pickle.dump(story,fp)

feature_set.append("no_of_words")
feature_set.append(no_of_words)
feature_set.append("no_of_emotion")
feature_set.append(no_of_emotion)
feature_set.append("no_of_punctuation")
feature_set.append(no_of_punctuation)
feature_set.append("word_avg_len_list")
feature_set.append(word_avg_len_list)
feature_set.append("sen_avg_len_val")
feature_set.append(sen_avg_len_val)
feature_set.append("no_of_form_inform")
feature_set.append(no_of_form_inform)
feature_set.append("no_of_email")
feature_set.append(no_of_email)
feature_set.append("no_of_call_numbers")
feature_set.append(no_of_call_numbers)
feature_set.append("no_of_characters")
feature_set.append(no_of_characters)
feature_set.append("no_of_alpha_characters")
feature_set.append(no_of_alpha_characters)
feature_set.append("no_of_digits")
feature_set.append(no_of_digits)
feature_set.append("freq_function_words_det")
feature_set.append(freq_function_words_det)
feature_set.append("no_of_short_words")
feature_set.append(no_of_short_words)
feature_set.append("no_of_social_words")
feature_set.append(no_of_social_words)
feature_set.append("no_of_emoticon")
feature_set.append(no_of_emoticon)
feature_set.append("once_occurring_words")
feature_set.append(once_occurring_words)
feature_set.append("twice_occurring_words")
feature_set.append(twice_occurring_words)
feature_set.append("voc_rich_list")
feature_set.append(voc_rich_list)
feature_set.append("voc_rich_lvl")
feature_set.append(voc_rich_lvl)
feature_set.append("freq_word_hist_det")
feature_set.append(freq_word_hist_det)
feature_set.append("keywords_list")
feature_set.append(keywords_list)
feature_set.append("freq_word_hist")
feature_set.append(freq_word_hist)
feature_set.append("word_time_det")
feature_set.append(word_time_det)
feature_set.append("vowel_freq")
feature_set.append(vowel_freq)
feature_set.append("no_of_indent")
feature_set.append(no_of_indent)
feature_set.append("goal_mined_list")
feature_set.append(goal_mined_list)
feature_set.append("no_of_para1")
feature_set.append(no_of_para1)
feature_set.append("no_of_para2")
feature_set.append(no_of_para2)

key_feature_names=["no_of_short_words","no_of_social_words","voc_rich_lvl","no_of_emoticon","no_of_punctuation","vowel_freq","keywords_list"]

'''
#print(feature_set)
#print(key_feature_set)
print(no_of_short_words)
print(no_of_emoticon)
print(no_of_email)
print(no_of_social_words)
print(no_of_form_inform)
print(no_of_words)
print(no_of_call_numbers)
#TwoD_graph(key_feature_set,3)
#print(no_of_para2)
hist_visualize("freq_word_len")
'''

if len(sys.argv)>4:
	print("Not ready")
	'''
	with open("test",'w') as fp:
		print(voc_rich_lvl)
		fp.write(str(voc_rich_lvl))
	'''
else:
	filename=str(sys.argv[2])+'.fset'
	if os.path.isfile(filename):
		with open(filename, 'rb') as fp:
		    feature_set_list=pickle.load(fp)
		feature_set_list.append(feature_set)
		with open(filename,'wb') as fp:
		    pickle.dump(feature_set_list,fp)
	else:
		feature_set_list.append(feature_set)
		with open(filename,'wb') as fp:
		    pickle.dump(feature_set_list,fp)

	temp_feature_list=[]
	p_temp_feature_list=[]

	set_len=int(len(feature_set)/2)
	list_len=len(feature_set_list)
	i=0
	feature_names=feature_set[0::2]
	while i<set_len:
		temp_feature_list.append(feature_names[i])
		temp_feature_list.append("=>")
		for f_list in feature_set_list:
			temp_feature_list.append(f_list[(i*2)+1])
		i+=1

	#print(feature_set_list)
	#k_feature_set.append()
	#print(no_of_short_words)
	for keys in key_feature_names:
		ind=temp_feature_list.index(keys)
		#end=temp_feature_list.index("=>",ind+2)-2
		j=0
		for j in range(list_len):
			if j==0:
				p_temp_feature_list.append(keys)
			p_temp_feature_list.append(temp_feature_list[j+ind+2])
		#key_process(p_temp_feature_list)
		#p_temp_feature_list=[]

	#print(p_temp_feature_list)
	k_feature_set=p_temp_feature_list
	#print(k_feature_set)
	filename=str(sys.argv[2])+'.kset'
	#kfeature_set_list.append(k_feature_set)

	if os.path.isfile(filename):
		with open(filename, 'rb') as fp:
		    kfeature_set_list=pickle.load(fp)
		kfeature_set_list.append(k_feature_set)
		#print(kfeature_set_list)
		with open(filename,'wb') as fp:
		    pickle.dump(kfeature_set_list,fp)
	else:
		kfeature_set_list.append(k_feature_set)
		with open(filename,'wb') as fp:
			pickle.dump(kfeature_set_list,fp)