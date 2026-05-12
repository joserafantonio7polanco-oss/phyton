# Y así es como podemos reescribir la totalidad de un archivo de texto
f = open('texto.txt', 'r', encoding='utf-8')
text = f.read()
print(text)
f.close()