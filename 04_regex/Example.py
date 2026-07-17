import re

print(re.match(r'hello', "hello world"))
print(re.match(r'hello', "Hello world"))
print(re.match(r'hello', "Hello world", flags=re.IGNORECASE))
print(re.match(r'world', 'hello world!'))
print(re.search(r'world', 'hello world!'))
print(re.sub(r'chien', 'chat', "Mon chien s'appelle Jean-Paul"))

html = """<p>Hello</p><p>World !</p>"""

print(re.findall(r'<p>.+?</p>', html))
print(re.findall(r'<p>(.+?)</p>', html))
print(re.findall(r'<(.+?)>(.+?)</.+?>', html))

m = re.search(r'<(.+?)>(.+?)</.+?>', html)

if m is not None:
    print(m.group())
    print(m.start())
    print(m.end())


print(re.findall(r'\d+(?=\s?€)', 'Café 3€, Thé 3€, eau 10 $'))
print(re.findall(r'\d+(?=\s?€)', 'Café 3 €, Thé 3\t€, eau 10 $'))
print(re.findall(r'\d+(?=\s?€)', 'Café 3    €, Thé 3\t€, eau 10 $'))
print(re.findall(r'(?<=é\s)\d+(?=\s*€)', 'Café 3    €, Thé 3\t\t\t€, eau 10 €'))
print(re.findall(r'(?<!é\s)\d+(?=\s*€)', 'Café 3    €, Thé 3\t\t\t€, eau 10 €'))

print(re.findall(r'python', 'Python est un chouette language!'))
print(re.findall(r'python', 'Python est un chouette language!', re.IGNORECASE))
