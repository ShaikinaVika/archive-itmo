file_in = open('yaml_file.yml','r',encoding='utf-8')
file_out = open('json_file.json','w',encoding='utf-8')

closing = {'{':'}','[':']'}
opening=[]
n=[]
def get_tag_and_text(line):
    while line[0]==' ' or line[0]=='-':
        line=line[1:]
    tag = line[:line.find(':')]
    text = line[line.find(':')+2:]
    text=text.strip()
    text=text.strip("\'")
    if text:
        text='"'+text+'"\n' 
    return tag,text

def q(a):
    while n[a]==0:
        a-=1
    return a
    
def open_brackets(line,difference,gap,):
    global closing,opening,n
    if '-' in line:
        if difference>0:
            line = '\t'*gap+'[\n' + line
            opening.append('[')
            n[gap]+=1
        line=line.replace('- ', '  {\n'+'\t'*gap) 
        opening.append('{')
        n[gap]+=1
    elif difference>0:
        line = '\t'*gap+'{\n' + line
        opening.append('{')
        n[gap]+=1
    return line

def close_brackets(line,next_gap,gap,next_line):
    global closing,opening,n
    if gap>next_gap:
        if n[gap]>1 and '-' in next_line:
            for i in range(sum(n[next_gap+1:])+1): 
                line += '\t'*gap+closing[opening.pop()] +'\n'
                n[q(gap)]-=1
            line+=','
        else:
            for i in range(sum(n[next_gap+1:])): 
                line += '\t'*gap+closing[opening.pop()] +'\n'
                n[q(gap)]-=1
    if '-' in next_line and gap==next_gap:
        line += '\t'*gap+closing[opening.pop()] +'\n'
        n[gap]-=1
    return line

def comma(line,difference,gap,next_gap):
    global closing,opening,n
    if difference<0 and gap==next_gap:
        mini=max(line.rfind('}'),line.rfind(']'))
        line = line[:mini+1]+','+line[mini+1:]
    if gap==next_gap:
        line = line.rstrip() + ',\n'
    if ',,' in line:
        line=line.replace(',,',',')
    return line

def create_object(line,next_line,difference,gap):
    global closing,opening,n
    next_gap=next_line.count('    ')+next_line.count('- ')
    if len(n)<gap+1:
        n.append(0)
    line=open_brackets(line,difference,gap)
    line=close_brackets(line,next_gap,gap,next_line)
    line=comma(line,difference,gap,next_gap)
    return line
        
ar=[]
for line in file_in:
    ar.append(line)

previous_gap=-1
for i in range(len(ar)):
    line=ar[i]
    gap=line.count('    ')+line.count('- ')
    tag,text=get_tag_and_text(line)
    line=line.replace(tag, '"'+tag+'"')
    line=line[:line.find(':')+2]+text
    if i+1<len(ar):
        line=create_object(line,ar[i+1],gap-previous_gap,gap)
    else:
        while len(opening)>0:
            line +='\t'*previous_gap+ closing[opening.pop()]+'\n'
            previous_gap-=1
    previous_gap=gap
    print(line,end='',file=file_out)
    