import array as arr
an = arr.array('i',[1,3,5,3,7,9,3,3])
print("original array = : "+str(an))
print ("number of occurneces of the number three in the said array: "+str(an.count(3)))
an.reverse()
print ("reverse order of the items: ")
print (str(an))