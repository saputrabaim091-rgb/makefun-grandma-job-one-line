import os
line = 'Grandma, I teach computers to guess what people want before they finish typing, then spend all day apologizing when they guess wrong.'
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt","w").write(line+"\n")
print(line)
