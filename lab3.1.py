file_in = open('yaml_file.yml','r',encoding='utf-8')
file_out = open('json_file.json','w',encoding='utf-8')
for line in file_in.readlines():
    print(line)
tag = []