file_in = open('yaml_file.yml','r',encoding='utf-8')
file_out = open('json_file.json','w',encoding='utf-8')

def comma(line):
    pass
previous_gap=-1
is_array_open=[False,-1]
for line in file_in:
    is_array='-' in line
    line=line.replace('-', ' ',1)
    gap=line.count('    ')
    line=line.lstrip()
    if gap==previous_gap:
        print(',\n',end='',file=file_out)
    if gap<previous_gap:
        print('    '*gap,end='',file=file_out)
        print('}\n',end='',file=file_out)
        if is_array_open[0] and is_array_open[1]<gap:
            print('    '*gap,end='',file=file_out)
            print(']\n',end='',file=file_out)
    if gap>previous_gap and is_array:
        print('    '*gap,end='',file=file_out)
        print('[\n',end='',file=file_out)
        is_array_open[0]=True
        is_array_open[1]=gap
    if gap>previous_gap or is_array:
        print('    '*gap,end='',file=file_out)
        print('{\n',end='',file=file_out)
    print('    '*gap,end='',file=file_out)
    line='\"'+line.rstrip().replace(':','":"',1).replace('" ','"')+'\"'
    line=line.replace('""','').replace("'",'')
    print(line,end='',file=file_out) 
    previous_gap=gap
