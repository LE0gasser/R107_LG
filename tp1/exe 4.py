Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
jour=3
heure=9
min=20
jour=(3*24)*60
minute=20
heure=9*60
minute=jour+heure+minute
print (minute)
4880
>>> x="sa"
>>> y="lut"
>>> y=y+"\n\tCesar"
>>> x
'sa'
>>> y
'lut\n\tCesar'
>>> print(y)
lut
	Cesar
>>> x+="lut"+"Jules"
>>> x
'salutJules'
>>> y
'lut\n\tCesar'
>>> pritn(y)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    pritn(y)
NameError: name 'pritn' is not defined. Did you mean: 'print'?
>>> print (y)
lut
	Cesar
>>> y=len(x)
>>> x
'salutJules'
>>> y
10
>>> print(y)
10
>>> y=len("bonjourjuju")
>>> x
'salutJules'
>>> y
11
>>> print(y)
11
>>> y="salut!"*2
>>> y
'salut!salut!'
>>> print(y)
salut!salut!
>>> x=len(y)
>>> x
12
>>> y
'salut!salut!'
>>> y.strip()
'salut!salut!'
>>> x
12
>>> y=y.strip()
>>> x
12
>>> y
'salut!salut!'
>>> print(y)
salut!salut!
