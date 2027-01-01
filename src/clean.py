import re,sys
f=sys.argv[1]; s=open(f).read()
s=re.sub(r"s='(\w+)' if 0 else '(\w+)'",r"s='\2'",s); s=re.sub(r"'[^']*' if 0 else ('[^']*')",r"\1",s)
s=re.sub(r"[KB]\([^\n;]*?\) if 0 else ","",s); assert ' if 0' not in s; open(f,'w').write(s)
