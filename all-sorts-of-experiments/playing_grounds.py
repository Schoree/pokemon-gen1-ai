import re

line = 'Aaa used an error or an error was used I don''t know'
pattern = r"used*error"
print(re.search(pattern, line).pos)
print(re.search(pattern, line).re)
print(re.search(pattern, line).regs)
print(re.search(pattern, line).lastgroup)
print(re.search(pattern, line).endpos)