Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets {}
a={1,3.6,6+7j,"python",True,False}
print(a)
{False, 1, 3.6, (6+7j), 'python'}
type(a)
<class 'set'>
a={1,2,3,4,5}
print(a)
{1, 2, 3, 4, 5}
a={1,2,3,4,5,5,6}
print(a)
{1, 2, 3, 4, 5, 6}
a={6,7,8,9}
a.add(10)
a
{6, 7, 8, 9, 10}
#is subset()
a={1,2,3,4,5,6,7}
b={5,6,7}
b.issubset(a)
True
a={4,5,6,7,8,9,10}
b={8,9,10}
a.issuperset(a)
True
a.issuperset(b)
True
b.issuperset(a)
False
a={6,7,8,9,10}
b={8,9,10,11,12,13}
a.union(b)
{6, 7, 8, 9, 10, 11, 12, 13}
b.union(a)
{6, 7, 8, 9, 10, 11, 12, 13}
a={11,12,11,13,14,15,16,17,18,19}
a.intersection(b)
{11, 12, 13}
# intersection means that prints comman elements from both sets
#union  means that join and prints the elements
#update
a={5,6,7,8,9,10}
b={8,9,10,11,12}
a.update(b)
a
{5, 6, 7, 8, 9, 10, 11, 12}
print(a)
{5, 6, 7, 8, 9, 10, 11, 12}
b.update(a)
b
{5, 6, 7, 8, 9, 10, 11, 12}
#update merges the set and result set is taken  as the set
a={ 4,5,6,7,8}
b={1,2,3,4,5}
a.difference(b)
{8, 6, 7}
b.difference(a)
{1, 2, 3}
d={3,4,5,6,7,8}
c={6,7,8,9,10}
d.symmetric_difference(c)
{3, 4, 5, 9, 10}
c.symmetric_difference(d)
{3, 4, 5, 9, 10}
a={5,6,7,8,9,10}
b={8,9,10,11,12}
a.symetric_update(b)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a.symetric_update(b)
AttributeError: 'set' object has no attribute 'symetric_update'
a.difference_update(b)
a
{5, 6, 7}
a
{5, 6, 7}
b
{8, 9, 10, 11, 12}
b.difference_update(a)
b
{8, 9, 10, 11, 12}
#intersection update
a={4,5,6,7,8,9}
b={1,2,3,4,5,6}
a.intersection_update(b)
a
{4, 5, 6}
a
{4, 5, 6}
b.intersection_update(a)
a
{4, 5, 6}
b
{4, 5, 6}
#union update
a={3,4,5,6,7,8}
b={1,2,3,4,5,6}
a.symmetric_difference_update(b)
a
{1, 2, 7, 8}
b
{1, 2, 3, 4, 5, 6}
a=
SyntaxError: invalid syntax
a={10,20,30,40,50}
b={30,40,50,60,70}
a.copy()
{50, 20, 40, 10, 30}
a.clear()
a
set()
b=set()
b.add()
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    b.add()
TypeError: set.add() takes exactly one argument (0 given)
b.add(70)
b
{70}
b.add(90,100)
Traceback (most recent call last):
  File "<pyshell#80>", line 1, in <module>
    b.add(90,100)
TypeError: set.add() takes exactly one argument (2 given)
a=[7,8,9,10,11}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '['
a={7,8,9,10}
a.remove(10)
a
{8, 9, 7}
a.pop()
8
a
{9, 7}
a={1,2,3,4,5}
a.discard(4)
a
{1, 2, 3, 5}
print(a)
{1, 2, 3, 5}
b={4,5,6,7,8}
c={1,2,3,4}
b.discard(c)
b
{4, 5, 6, 7, 8}
c
{1, 2, 3, 4}
a={5,6,7,8,9}
>>> len(5)
Traceback (most recent call last):
  File "<pyshell#97>", line 1, in <module>
    len(5)
TypeError: object of type 'int' has no len()
>>> len(a)
5
>>> a={4,5,6,7,8}
>>> b={7,8,9,10}
>>> a.disjoint()
Traceback (most recent call last):
  File "<pyshell#101>", line 1, in <module>
    a.disjoint()
AttributeError: 'set' object has no attribute 'disjoint'. Did you mean: 'isdisjoint'?
>>> a.disjoint(b)
Traceback (most recent call last):
  File "<pyshell#102>", line 1, in <module>
    a.disjoint(b)
AttributeError: 'set' object has no attribute 'disjoint'. Did you mean: 'isdisjoint'?
>>> a.isdisjoint(b)
False
>>> print("hi"*3)
hihihi
>>> a=[9,1,5,2,8,4,6,3,7,0]
>>> #[7,6,4,3,0,9,8,5,2,1]
>>> a1=a[0:5]
>>> a1
[9, 1, 5, 2, 8]
>>> a2
Traceback (most recent call last):
  File "<pyshell#109>", line 1, in <module>
    a2
NameError: name 'a2' is not defined. Did you mean: 'a'?
>>> a2=[5:10]
SyntaxError: invalid syntax
>>> a2=a[5:10]
>>> a2
[4, 6, 3, 7, 0]
>>> a1.sort()
>>> a1
[1, 2, 5, 8, 9]
>>> a2.sort()
>>> a2
[0, 3, 4, 6, 7]
>>> c=a1+a2
>>> c
[1, 2, 5, 8, 9, 0, 3, 4, 6, 7]
a1.reverse()
a1
[9, 8, 5, 2, 1]
a2.reverse()
a2
[7, 6, 4, 3, 0]
c=a2+a1
c
[7, 6, 4, 3, 0, 9, 8, 5, 2, 1]
int("hello")
Traceback (most recent call last):
  File "<pyshell#125>", line 1, in <module>
    int("hello")
ValueError: invalid literal for int() with base 10: 'hello'
int("1")
1
int(0)
0
int(1)
1
int("0")
0
int("6")
6
int("p")
Traceback (most recent call last):
  File "<pyshell#131>", line 1, in <module>
    int("p")
ValueError: invalid literal for int() with base 10: 'p'
