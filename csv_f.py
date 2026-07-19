import csv
import pickle
import sys
filename='csvr.csvr'


auth_no_of_words=[]
used=set()
csvrn=[]
if len(sys.argv)<2:
	with open(filename, 'rb') as fp:
		csvrn=pickle.load(fp)
else:
	with open(str(sys.argv[1])+'_csvr_test.csvr', 'rb') as fp:
		csvrn=pickle.load(fp)

csvr_def=[]
with open('csvr_def.csvr', 'rb') as fp:
	csvr_def=pickle.load(fp)

csvrn_n=csvrn[0::2]

unique = [x for x in csvrn_n if x not in used and (used.add(x) or True)]

csvrn_n_pos=[]
for unique_ele in unique:
	indices = [i for i, x in enumerate(csvrn) if x == unique_ele]
	csvrn_n_pos.append(indices)

print(len(csvr_def))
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
	print(auth_data)
	for i in range(len(auth_name)):
		csv_data+=auth_name[i]+','
		for ele in range(len(auth_data[i])):
			csv_data+=str(auth_data[i][ele])+','
		csv_data+='\n'
	if len(sys.argv)<2:
		with open('csvr_'+str(csvr_def[csvr_def_ele])+'.csv','w') as f:
			f.write(csv_data)
	else:
		with open(str(sys.argv[1])+'_csvr_'+csvr_def[csvr_def_ele]+'.csv','w') as f:
			f.write(csv_data)

	
'''
with open('csvr.csv', 'w') as writeFile:
	writeFile.write(csv_data)
'''