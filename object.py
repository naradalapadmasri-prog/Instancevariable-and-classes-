
Write  a  program  to  add  two  objects  where  each  object  has  three  values  and
store  results  in  third object

1st  object   --->  x = 10 , y = 20 , z = 30

2nd  object --->  x = 40 , y = 50 , z = 60

3rd  object  --->  x = 10 + 40 = 50 , y = 20 + 50 = 70 , z = 30 + 60 = 90


class  Test:
	def  get(self):
		self.x=eval(input("enter first side of traingle:"))
		self.y=eval(input("enter second side of triangle:"))
		self.z=eval(input("enter third side of triangle:"))
		#How  to  read  inputs  into  variables  x , y  and  z  
	def   add(self , m , n):
		self.x=m.x+n.x
		self.y=m.y+n.y
		self.z=m.z+n.z
		#How  to  add  objects  m  and  n  and  store  results  in  object 
	def  disp(self):
		print("x:", self.x)
		print("y:", self.y)
		print("z:", self.z)
		#How  to  print  object  
# End  of  the  class
#How  to  create  three  Test  class  objects  a , b  and  c
a=Test()
b=Test()
c=Test()
print('First  Object')
#How  to  read  inputs  into  object  'a'
a.get()
print('Second  Object')
#How  to  read  inputs  into  object  'b'
b.get()
#How  to  add  objects  a  and  b  and  store  results in  object  'c'
c.add(a,b)
print('Addition  results')
#How  to  print  object  'c'
c.disp()


class Student_Marks:
	def get(self):
		self.telugu=int(input("enter telugu marks:"))
		self.english=int(input("enter english marks:"))
		self.maths=int(input("enter maths marks:"))
		
		
	def add(self, m, n):
		self.telugu=m.telugu+n.telugu
		self.english=m.english+n.english
		self.maths=m.maths+n.maths
		
		
		
	def disp(self):
		print("telugu:", self.telugu)
		print("english:", self.english)
		print("maths:", self.maths)
	
S1=Student_Marks()
S2=Student_Marks()
S3=Student_Marks()


print("first object:")
S1.get()

print("second object:")
S2.get()

S3.add(S1,S2)
print("final marks:")
 
S3.disp()

class   c1:
	def  m1(self):
		x = 10
		self . x = 20
		print(x)
		print(self . x)
		x += 5
		self . x += 7
	def   m2(self):
#		print(x)
		print(self . x)
		self . x += 6
# End  of  the  class
a = c1()
a . m1()
a . m2()
print(a . x)
#print(self . x)
#print(x)