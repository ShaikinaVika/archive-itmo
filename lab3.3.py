#удалить тех, у кого инициалы начинаются на одну букву
import re
tests=["2 Петров П.П. P3116 Анищенко А.А. P3113 Примеров Е.В. P3116 Иванов И.И. P3116", 
       "2 Петров П.П. P3116 Анищенко А.А. P3116 Примеров Е.В. P3116 Иванов И.И. P3115", 
       "1 Петров П.П. Анищенко А.А. P3113 pПримеров Е.В. P3116 Иванов И.И. P3116", 
       "0", 
       "1 Петров-Петров П.П. P3116 Анищенко-Петров А.А. P3116 Примеров Е.В. P3116 Иванов И.И. P3116"] 
pattern = r'\b[А-Я][а-я]+(?:-[А-Я][а-я]+){,1}\s[А-Я]\.[А-Я]\.\sP\d{4}\b'
secondPartOfSecondName=r'-[А-Я][а-я]+'
bigLettersNumbers=r'[^А-Я0-9]'
for test in tests:
    print(f'в тесте {tests.index(test)+1} найдено:')
    c=0
    for secondName in re.findall(pattern,test):
        lst = [i for i in re.split(bigLettersNumbers,''.join(re.split(secondPartOfSecondName,secondName))) if i]
        if lst[3] !='3116' or not (lst[0]==lst[1]==lst[2]):
            print(secondName)
            c+=1
    if int(test.split()[0])==c:
        print('тест прошел успешно!',end='\n\n')