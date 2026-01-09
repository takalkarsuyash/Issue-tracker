import urllib.request
try:
    print(urllib.request.urlopen("http://localhost:5050").getcode())
except Exception as e:
    print(e)
