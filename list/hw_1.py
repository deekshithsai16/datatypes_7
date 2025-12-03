a=[7,6,7,5,8,0,[5,88,7,(9,3,"81732",5,5,9),7,33,7,6,7],6,9,(9,44,0,"436",718),89,85,74,42,"04"]
print(a)
print(type(a))
print(a[6:8:1][-2][-6][2][2])	
print(int(a[6:8:1][-2][-6][2][2]))#print "81732" fetch 7 convert into octal
print(oct(int(a[6:8:1][-2][-6][2][2])))


print(a[10])			#print 89
print(a[6:8:1][-2][-4])		#print 33
print(a[6::1][-6][1])		#print 44
print(a[7:9:1])			#print 6,9
print(a[-2:-5:-1])		#print 42,74,85
print(a[6::1][-6][1::-1])	#print 44,9
print(a[6::1][-6][-1])		#print from last 1st tuple
print(str(a[6::1][-6][-1]))
print(type(str(a[6::1][-6][-1])))#print last tuple element in reverse
print(str(a[6::1][-6][-1])[::-1])
 	
