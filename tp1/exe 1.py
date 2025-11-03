Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>>  nom = "Gasser"
... >>> prenom = "Léo"
... >>> math = 14
... >>> anglais = 15
... >>> info = 13
... >>> promotion = 2025
... >>> m= (math+anglais+info)/3
... >>> print m
...   File "<python-input-8>", line 1
...     print m
...     ^^^^^^^
... SyntaxError: Missing parentheses in call to 'print'. Did you mean print(...)?
... >>> m = 0
... >>> m= (math+anglais+info)/3
... >>> print (m)
... 14.0
... >>> type(m)
... <class 'float'>
... >>> type(nom)
... <class 'str'>
... >>> type(math)
... <class 'int'>
... >>> type(preneom)
... Traceback (most recent call last):
...   File "<python-input-15>", line 1, in <module>
...     type(preneom)
...          ^^^^^^^
... NameError: name 'preneom' is not defined. Did you mean: 'prenom'?
... >>> type(prenom)
... <class 'str'>
... >>> type(promotion)
... <class 'int'>
... >>> print("L’étudiant" nom prenom "de la promotion" promotion "a une moyenne de" m)
...   File "<python-input-18>", line 1
...     print("L’étudiant" nom prenom "de la promotion" promotion "a une moyenne de" m)
...           ^^^^^^^^^^^^^^^^
... SyntaxError: invalid syntax. Perhaps you forgot a comma?
... >>> print('L’étudiant' nom prenom 'de la promotion' promotion 'a une moyenne de' m)
...   File "<python-input-19>", line 1
...     print('L’étudiant' nom prenom 'de la promotion' promotion 'a une moyenne de' m)
...           ^^^^^^^^^^^^^^^^
... SyntaxError: invalid syntax. Perhaps you forgot a comma?
... >>> print('L’étudiant', nom ,prenom ,'de la promotion', promotion ,'a une moyenne de', m)
... L’étudiant Gasser Léo de la promotion 2025 a une moyenne de 14.0
... >>>
SyntaxError: unexpected indent
