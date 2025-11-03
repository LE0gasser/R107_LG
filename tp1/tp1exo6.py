Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> minute=int(input())
2964
>>> jour=(minute//60)//24
>>> minute=(minute%60)%24
>>> heure=minute//60
>>> minute=minute%60
>>> print (jour, heure, minute)
2 0 0
