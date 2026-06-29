import re

file_in = open('yaml_file_tuesday.yml', 'r', encoding='utf-8').read()
yaml_length = len(file_in)
yaml_ind = 0
yaml_gaps = ''
obj_gap=-1
is_from_list=False

def yaml_parсe():
    global yaml_ind
    res = None

    if file_in[yaml_ind] == '-':
        res = yaml_list()
    elif re.match(r'[a-zа-я]',file_in[yaml_ind],re.IGNORECASE):
        res = yaml_dict()
    else:
        print('хуйню вводишь')
    return res

def yaml_num():
    global yaml_ind
    
    res = ''
    if re.match('\d\d:\d\d',file_in[yaml_ind:yaml_ind+5]):    
        a=file_in[yaml_ind:yaml_ind+5]   
        yaml_ind+=6
        return a
        
    else:
        while (yaml_ind < yaml_length) and (file_in[yaml_ind] in '1234567890-eE.'):
            res += file_in[yaml_ind]
            yaml_ind += 1

        res = re.sub(r'\.0*$', '', str(float(res)))

        return float(res) if '.' in res else int(res)

def yaml_string():
    global yaml_ind

    res = ''

    while (yaml_ind < yaml_length) and not (re.search(r'.*?:', res) or re.search(r'.*?\n', res)):
        res += file_in[yaml_ind]
        yaml_ind += 1
    if re.search(r'\btrue\b', res,re.IGNORECASE):
        return True
    elif re.search(r'\bfalse\b', res,re.IGNORECASE):
        return False
    else:
        return res[:-1]
    
def yaml_literal():
    global yaml_ind

    if file_in[yaml_ind] == 'n':
        res = 'null'
        yaml_ind += 4
    elif file_in[yaml_ind] == 't':
        res = 'true'
        yaml_ind += 4
    else:
        res = 'false'
        yaml_ind += 5

    return res

def yaml_gap():
    global yaml_ind

    res = ''

    while (yaml_ind < yaml_length) and (file_in[yaml_ind]==' ' or file_in[yaml_ind]=='-'):
        res += file_in[yaml_ind]
        yaml_ind += 1
    if len(res)%2==0:
        return res 
    else: return yaml_gaps

def yaml_dict():
    global yaml_ind,obj_gap,yaml_gaps,is_from_list
    obj_gap=len(yaml_gaps)//4
    #('создали словарь')
    res = {}
    key = ''
    #('+',file_in[yaml_ind],'+',obj_gap,len(yaml_gaps)//4)
    while (yaml_ind < yaml_length) and (obj_gap<=len(yaml_gaps)//4):
        c=''
        #('"',file_in[yaml_ind],'"',len(yaml_gaps)//4,yaml_gaps,obj_gap,key)
        if file_in[yaml_ind] in [' ', '-']:# ':', ',', '\n']:
            #('считает пробелы в словаре')
            while file_in[yaml_ind] in [' ', '-']:
                c+=file_in[yaml_ind]
                yaml_ind += 1
                if len(c)%2==0:
                    #('поменял пробелы с ловре')
                    yaml_gaps=c
        elif file_in[yaml_ind] in ['\n','"',"'"]:
            yaml_ind+=1
            #('встретили н в словаре')
        elif obj_gap<len(yaml_gaps)//4 and '-' in yaml_gaps and key:
            #('отправили список в словаре')
            res[key] = yaml_list()
            key = ''
        elif (obj_gap<len(yaml_gaps)//4 and key):
            #('отправили словарь в словаре')
            res[key] = yaml_dict()
            key = ''
        elif re.match(r'[a-zа-я]',file_in[yaml_ind],re.IGNORECASE) and key:
            #('взяли текст в словаре')
            res[key] = yaml_string()
            key = ''
        elif file_in[yaml_ind] in '1234567890' and key:
            #('взяли цифру в словаре')
            res[key] = yaml_num()
            key = ''
        elif '-' in yaml_gaps and is_from_list and len(res)>0:
            yaml_gaps = yaml_gaps.replace('-',' ',1)
            print('ppp')
            is_from_list=False
            break
        elif re.match(r'[a-zа-я]',file_in[yaml_ind],re.IGNORECASE) and not key:
            #('взяли тэг в словаре')
            key = yaml_string()
        
        else:
            res[key] = yaml_literal()
            key = ''

    obj_gap-=1
    #('вышли из словаря')
    return res



def yaml_list():
    global yaml_ind,yaml_gaps,obj_gap,is_from_list
    obj_gap=len(yaml_gaps)//4
    res = []
    print('q')
    #('зашли в список')
    #('-',file_in[yaml_ind],'-',obj_gap,len(yaml_gaps)//4)
    while (yaml_ind < yaml_length) and (obj_gap<=len(yaml_gaps)//4):
        print('w')
        is_from_list=True
        c=''
        #('[',file_in[yaml_ind],']',len(yaml_gaps)//4,yaml_gaps,obj_gap)
        if file_in[yaml_ind] in [' ', '-']:# ':', ',', '\n']:
            #('считаем пробелы в списке')
            while file_in[yaml_ind] in [' ', '-']:
                c+=file_in[yaml_ind]
                yaml_ind += 1
                if len(c)%2==0:
                    #('поменял пробелы в списке')
                    yaml_gaps=c
                    yaml_gaps=yaml_gaps.replace('-',' ',1)
        elif file_in[yaml_ind]=='\n':
            #('встретили н в списке')
            yaml_ind+=1
        elif obj_gap<len(yaml_gaps)//4 and '-' in yaml_gaps:
            print('yes')
            #('отправили список в списке')
            res.append(yaml_list())
        elif obj_gap<len(yaml_gaps)//4 or re.match(r'[a-zа-я].*:',file_in[yaml_ind:],re.IGNORECASE):
            #('отправили словарь в списке')
            res.append(yaml_dict())
        elif file_in[yaml_ind] in '1234567890':
            #('встретили цифру в списке')
            res.append(yaml_num())
        elif re.match(r'[a-zа-я]',file_in[yaml_ind],re.IGNORECASE):
            #('встретили слово в списке')
            res.append(yaml_string())
        else:
            res.append(yaml_literal())
    #('вышли из списка')
    obj_gap-=1
    return res

json_file = open('json_file.json', 'w', encoding='utf-8')
yaml_tab = 0


def json_parce(yaml_input):
    print(yaml_input)
    if yaml_input == 'null':
        json_file.write('че за хуйня')
    elif yaml_input in ['true', 'false']:
        json_file.write('\t' * yaml_tab + yaml_input + '\n')
    elif type(yaml_input) is str:
        json_file.write('\t' * yaml_tab + yaml_input + '\n')
    elif type(yaml_input) is list:
        print('list')
        json_list('',yaml_input,False)
    else:
        json_dict(yaml_input,False)


def json_dict(dictionary,is_part):
    print(dictionary)
    global yaml_tab
    json_file.write('\t' * yaml_tab +'{\n')
    c=0
    for key, value in dictionary.items():
        c+=1
        if c<len(dictionary):
            pat=',\n'
            will_part=True
        else:
            pat='\n'
            will_part=False
        if not value:
            json_file.write('\n')
        elif value in [True, False]:
            json_file.write('\t' * yaml_tab + f'"{key}": ' + str(value).lower() + pat)
        elif type(value) is list:
            #json_file.write('\t' * yaml_tab + f'"{key}": ' + '[\n')
            yaml_tab += 1

            json_list(key,value,will_part)

            yaml_tab -= 1
            #json_file.write('\t' * yaml_tab + ']' + pat)
        elif type(value) is dict:
            json_file.write('\t' * yaml_tab + f'"{key}":\n')
            yaml_tab += 1

            json_dict(value,will_part)

            yaml_tab -= 1
            #json_file.write(pat)
        else:
            json_file.write('\t' * yaml_tab + f'"{key}": "{value}"' + pat)
    patt='\n'
    if is_part: patt=',\n'    
    json_file.write('\t' * yaml_tab + '}' + patt)


def json_list(key,array,is_part):
    global yaml_tab
    c=0
    if key: 
        json_file.write('\t' * yaml_tab + f'"{key}": ' + '[\n')
    else:
        json_file.write('\t' * yaml_tab + '[\n')
    for item in array:
        c+=1
        if c<len(array):
            pat=',\n'
            will_part=True
        else:
            pat='\n'
            will_part=False
        if item == 'null':
            json_file.write('\n')
        elif item in [True, False]:
            json_file.write('\t' * yaml_tab + str(item).lower() + pat)
        elif type(item) is list:
            #json_file.write('\t' * yaml_tab + f'"{name}": ' + '[\n')
            yaml_tab += 1
            json_list(item,will_part)

            yaml_tab -= 1
            json_file.write('\t' * yaml_tab + ']' + pat)
        elif type(item) is dict:
            #json_file.write('\t' * yaml_tab + f'"{name}": ' + '{\n')
            yaml_tab += 1

            json_dict(item,will_part)

            yaml_tab -= 1
            #json_file.write('\t' * yaml_tab + '}' + '\n')
        else:
            json_file.write('\t' * yaml_tab + f'"{item}"' + pat)
    patt='\n'
    if is_part: patt=',\n' 
    json_file.write('\t' * yaml_tab + ']' + patt)

json_parce(yaml_parсe())