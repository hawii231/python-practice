names=list()
names=['alem','abebe',1,23.4,True]
print(type(names))
print(len(names))
print(names[3])
#negative indexting start from -1
print(names[-4])
#unpacking list
names=['hanna','alex','abel','yakob','mike']
first,second,*third= names
print(third)
#slicing
new_list=names[2:3]
print(new_list)
new_list=names[-4:-2]
print(new_list)
#modifing
names[0]='alem'
print(names)
#checking elemet that found in alist 
print('hanna'in names)
print('alex' in names)
#adding items to a list
names.append('hanna')
print(names)
#inserting items in a sppecif index 
names.insert(2,'kal')
print(names)
#remove
names.remove('hanna')
#pop
names.pop('alex')
#names.clear()clear all the element
new_list=names.copy()# copyin a list

numers=[45,33,21,2]
newest_list=numers+ names #joining list
newest_list=numers.extend(names)
print(new_list.count())
index=names.index('alem') #finding index
print(names.reverse())
print(names.sort())