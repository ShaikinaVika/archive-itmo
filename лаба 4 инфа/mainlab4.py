file_in = open('yaml_file_tuesday.yml','r',encoding='utf-8')
file_out = open('json_file.json','w',encoding='utf-8')

array_help=[]

def get_object(object_beginning):
    global array_help
    gap=array_help[object_beginning][0]
    result=[]
    was_gap=False
    for i in range(object_beginning,len(array_help)):
        if array_help[i][0]==gap:
            result.append(array_help[i][2])
            was_gap=False
        elif array_help[i][0]>gap and not was_gap:
            result.append(get_object(i))
            was_gap=True
        elif array_help[i][0]<gap: break
    if array_help[object_beginning][1]: return '[{' + ',\n'.join(result) + '}]' 
    else: return '{\n' + ',\n'.join(result) + '}'

for line in file_in:
    is_array='-' in line
    line=line.replace('- ','  ',1)
    gap=line.count('    ')
    if is_array:
        line='},{\n'+'    '*gap+'"'+line.strip().replace(':','":"',1).replace('" ','"')+'\"'
    else:
        line='    '*gap+'"'+line.strip().replace(':','":"',1).replace('" ','"')+'\"'
    line=line.replace('""','').replace("'",'')
    array_help.append([gap,is_array,line])

print(get_object(0).replace(',\n{','{').replace(',\n[','[').replace(',\n}','}').replace('{},',''),file=file_out)