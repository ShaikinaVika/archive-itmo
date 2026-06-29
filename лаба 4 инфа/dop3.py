import re

file_in = open('test.yml', 'r', encoding='utf-8').read()
yaml_length = len(file_in)
yaml_ind = 0
yaml_gaps = ''
obj_gap=-1
is_from_list=False
anchor={}
is_anchor=False
anch1=anch=''

def yaml_parсe():
    global yaml_ind
    res = None

    while file_in[yaml_ind]=='#':
        while file_in[yaml_ind] !='\n':
            yaml_ind+=1
        yaml_ind+=1
    if file_in[yaml_ind] == '-':
        res = yaml_list()
    elif re.match(r'[a-zа-я]',file_in[yaml_ind],re.IGNORECASE):
        res = yaml_dict()
    else:
        print('неверный ввод')
    return res

def yaml_tag():
    global yaml_ind

    res = ''
    while (yaml_ind < yaml_length) and not re.search(r'.*?:', res):
        res += file_in[yaml_ind]
        yaml_ind += 1
    return res[:-1]
    
def yaml_string():
    global yaml_ind

    res = ''
    while (yaml_ind < yaml_length) and not re.search(r'.*?\n', res):
        if file_in[yaml_ind]=='#':
            res=res.rstrip()
            break
        res += file_in[yaml_ind]
        yaml_ind += 1
    if res[-1]=='\n':
        yaml_ind -= 1
        res=res[:-1]
    if re.search(r'\btrue\b', res,re.IGNORECASE):
        return True
    elif re.search(r'\bfalse\b', res,re.IGNORECASE):
        return False
    if res.isdigit() or res.replace('.','',1).isdigit():
        return float(res) if '.' in res else int(res) 
    elif res[-1] in ["'",'"']:
        return res[:-1]
    else: 
        return res.rstrip('\n')

def lines():
    global yaml_ind,yaml_gaps,is_from_list
    
    type_of_string=file_in[yaml_ind]
    yaml_ind+=2
    res=''
    base=len(yaml_gaps)
    while (yaml_ind < yaml_length):
        if file_in[yaml_ind] in [' ','\n']:
            if file_in[yaml_ind]=='\n':
                res+='\n'
            yaml_gap()
            res+=' '
        if (len(yaml_gaps)==base and not is_from_list) or file_in[yaml_ind-2]=='-': 
            is_from_list=False
            break
        res += file_in[yaml_ind]
        yaml_ind += 1
    
    if type_of_string=='|':
        return res.strip().replace('\n ','\\n')+'\\n'
    else: 
        return res.strip().replace('\n ',' ')+'\\n'

def yaml_gap():
    global yaml_gaps,yaml_ind
    c=''
    
    if yaml_ind<yaml_length and file_in[yaml_ind]=='\n':
        if re.match(r'\n[#\w]',file_in[yaml_ind:yaml_ind+2]):
            yaml_gaps = ''
        yaml_ind += 1

    while yaml_ind<yaml_length and file_in[yaml_ind] in [' ', '-']:
        c+=file_in[yaml_ind]
        yaml_ind += 1
        if len(c)%2==0:
            yaml_gaps=c


def yaml_dict():
    global yaml_ind,obj_gap,yaml_gaps,is_from_list,anchor,is_anchor,anch,anch1
    
    obj_gap=len(yaml_gaps)//4
    res = {}
    key = ''
    while (yaml_ind < yaml_length) and (obj_gap<=len(yaml_gaps)//4):
        if file_in[yaml_ind] in [' ', '-','\n']:
            if file_in[yaml_ind]=='\n':
                if re.match(r'\n\w',file_in[yaml_ind:yaml_ind+2]) and key:
                    yaml_ind += 1
                    res[key] = yaml_dict()
                    key = ''
            yaml_gap()
        elif file_in[yaml_ind] in ['"',"'"]:
            yaml_ind+=1
        elif obj_gap<len(yaml_gaps)//4 and '-' in yaml_gaps and key:
            res[key] = yaml_list()
            key = ''
        elif obj_gap<len(yaml_gaps)//4 and key:
            res[key] = yaml_dict()
            key = ''
        elif file_in[yaml_ind] in ['|','>'] and key:
            res[key] = lines()
            key=''
        elif '-' in yaml_gaps and is_from_list and len(res)>0:
            yaml_gaps = yaml_gaps.replace('-',' ',1)
            is_from_list=False
            break
        elif re.match(r'[a-zа-я]',file_in[yaml_ind],re.IGNORECASE) and not key:
            key = yaml_tag()
        elif file_in[yaml_ind]=='#':
            while yaml_ind < yaml_length and file_in[yaml_ind] !='\n':
                yaml_ind+=1
        elif file_in[yaml_ind]=='&':
            anch=re.match(r'&\w[\w\d]+\b',file_in[yaml_ind:]).group()[1:]
            yaml_ind+=len(anch)+1
            is_anchor=True
        elif file_in[yaml_ind:yaml_ind+5]=='<<: *':
            anch1=re.match(r'<<: \*\w[\w\d]+\b',file_in[yaml_ind:]).group()[5:]
            yaml_ind+=len(anch1)+5
            res.update(anchor[anch1])
        elif key:
            res[key] = yaml_string()
            key = ''
        else:
            print('непорядок в словаре')
            yaml_ind+=1
    if is_anchor:
        anchor[anch]=res
    is_anchor=False
    obj_gap-=1
    return res


def yaml_list():
    global yaml_ind,yaml_gaps,obj_gap,is_from_list
    obj_gap=len(yaml_gaps)//4
    res = []
    while (yaml_ind < yaml_length) and (obj_gap<=len(yaml_gaps)//4):
        is_from_list=True
        if file_in[yaml_ind] in [' ', '-','\n']:
            yaml_gap()
        elif obj_gap<len(yaml_gaps)//4 and '-' in yaml_gaps:
            res.append(yaml_list())
        elif re.match(r'[a-zа-я].*:',file_in[yaml_ind:],re.IGNORECASE):
            res.append(yaml_dict())
        elif file_in[yaml_ind] in ['|','>']:
            res.append(lines())
        elif file_in[yaml_ind]=='#':
            while yaml_ind<yaml_length and file_in[yaml_ind] !='\n':
                yaml_ind+=1
        else:
            res.append(yaml_string())
    obj_gap-=1
    return res

json_file = open('json_file.json', 'w', encoding='utf-8')
yaml_tab = 0


def json_parce(yaml_input):
    if yaml_input in [True, False]:
        json_file.write('\t' * yaml_tab + yaml_input + '\n')
    elif type(yaml_input) is str:
        json_file.write('\t' * yaml_tab + yaml_input + '\n')
    elif type(yaml_input) is list:
        json_list('',yaml_input,False)
    else:
        json_dict(yaml_input,False)


def json_dict(dictionary,is_part_of_array):
    global yaml_tab
    json_file.write('\t' * yaml_tab +'{\n')
    yaml_tab += 1
    c=0
    for key, value in dictionary.items():
        c+=1
        if c<len(dictionary):
            pat=',\n'
            will_part=True
        else:
            pat='\n'
            will_part=False
        if value in [True, False]:
            json_file.write('\t' * yaml_tab + f'"{key}": ' + str(value).lower() + pat)
        elif type(value) is list:
            json_file.write('\t' * yaml_tab + f'"{key}": ' + '[\n')
            json_list(key,value,will_part)
        elif type(value) is dict:
            json_file.write('\t' * yaml_tab + f'"{key}":\n')
            json_dict(value,will_part)
        elif type(value) is str:
            json_file.write('\t' * yaml_tab + f'"{key}": "{value}"' + pat)
        elif type(value) is int or type(value) is float:
            json_file.write('\t' * yaml_tab + f'"{key}": {value}' + pat)

    patt='\n'
    yaml_tab -= 1
    if is_part_of_array: patt=',\n'    
    json_file.write('\t' * yaml_tab + '}' + patt)


def json_list(key,array,is_part_of_array):
    global yaml_tab
    yaml_tab += 1
    c=0
    if not key:
        json_file.write('\t' * yaml_tab + '[\n')
    for item in array:
        c+=1
        if c<len(array):
            pat=',\n'
            will_part=True
        else:
            pat='\n'
            will_part=False
        if item in [True, False]:
            json_file.write('\t' * yaml_tab + str(item).lower() + pat)
        elif type(item) is list:
            json_list(item,will_part)
            json_file.write('\t' * yaml_tab + ']' + pat)
        elif type(item) is dict:
            json_dict(item,will_part)
        elif type(item) is str:
            json_file.write('\t' * yaml_tab + f'"{item}"' + pat)
        elif type(item) is int or type(item) is float:
            json_file.write('\t' * yaml_tab + f'{item}' + pat)
    patt='\n'
    yaml_tab -= 1
    if is_part_of_array: patt=',\n' 
    json_file.write('\t' * yaml_tab + ']' + patt)

json_parce(yaml_parсe())