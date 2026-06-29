import yaml
import json

file_in = open('yaml_file_tuesday.yml','r',encoding='utf-8')
file_out = open('json_file.json','w',encoding='utf-8')

yaml_object = yaml.safe_load(file_in)
json.dump(yaml_object, file_out, ensure_ascii=False, indent=2)