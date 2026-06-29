from re import *
file_in = open('yaml_file.yml','r',encoding='utf-8')
file_out = open('json_file.json','w',encoding='utf-8')

closing = {'{':'}','[':']'}
opening=[]
n=[]
def get_tag_and_text(line):
    line=sub(r'\-','',line)
    line=sub(r'\n|^\s*','',line)
    tag, text= split(r'\:',line,1)[0],split(r'\:',line,1)[1]
    text=sub(r'\s','',text,1)
    if text:
        text='"'+text+'"\n' 
    else:
        text=''
    return tag,text

def q(a):
    while n[a]==0:
        a-=1
    return a
    
def create_object(line,next_line,difference,gap):
    global closing,opening,n
    next_gap=len(findall(r'\s{4}|\-',next_line))
    if len(n)<gap+1:
        n.append(0)
    if len(findall(r'\-',line))>0:
        if difference>0:
            line = sub(r'', r'\t'*gap+r'[\n',line,1)
            opening.append('[')
            n[gap]+=1
        line=sub(r'\- ', r'  {\n'+r'\t'*gap,line)
        opening.append('{')
        n[gap]+=1
    elif difference>0:
        line = sub(r'', r'\t'*gap+r'{\n',line,1)
        opening.append('{')
        n[gap]+=1
    if gap>next_gap:
        if n[gap]>1 and len(findall(r'\-',next_line)):
            for i in range(sum(n[next_gap+1:])+1): 
                line += '\t'*gap+closing[opening.pop()] +'\n'
                n[q(gap)]-=1
            line+=','
        else:
            for i in range(sum(n[next_gap+1:])): 
                line += '\t'*gap+closing[opening.pop()] +'\n'
                n[q(gap)]-=1
    if len(findall(r'\-',next_line)) and gap==next_gap:
        line += '\t'*gap+closing[opening.pop()] +'\n'
        n[gap]-=1
    if difference<0 and gap==next_gap:
        mini=max(line.rfind('}'),line.rfind(']'))
        line = line[:mini+1]+','+line[mini+1:]
    if gap==next_gap:
        line = line.rstrip() + ',\n'
    if len(findall(r',,',line)):
        line=sub(',,',',',line)
    return line
        
ar=[]
for line in file_in:
    ar.append(line)

previous_gap=-1
for i in range(len(ar)):
    line=ar[i]
    gap=len(findall(r'\s{4}|\-',line))
    tag,text=get_tag_and_text(line)
    line=sub(tag, '"'+tag+'"',line)
    line=line[:line.find(':')+2]+text
    if i+1<len(ar):
        line=create_object(line,ar[i+1],gap-previous_gap,gap)
    else:
        while len(opening)>0:
            line +='\t'*previous_gap+ closing[opening.pop()]+'\n'
            previous_gap-=1
    previous_gap=gap
    print(line,end='',file=file_out)
    