
def desk():
    print('-'*20)
    print('添加学员')
    print('删除学员')
    print('修改学员信息')
    print('查询学员信息')
    print('显示所有学员信息')
    print('退出系统')
    print('-'*20)
desk()
student=[]

def num1():    #添加学员
    new_name=input('你想添加的学员为；')
    new_id=input('学号为：')
    new_number=input('手机号为：')
    global student
    for i in student:
        if i==new_name:
            print('该学员已存在')
            return
    dict1={}
    dict1['name']=new_name
    dict1['id']=new_id
    dict1['number']=new_number
    student.append(dict1)
    print(student)
    desk()
def num2():    #删除学员
    global student
    b=input('你想删除的学员：')
    for i in student:
        if b==i['name']:
            student.remove(i)
            break
    else:
        print('该学员不存在')

def num3():    #修改学员信息
    global student
    c=input('请输入要修改的学员姓名')
    for i in student:
        if c==i['name']:
            i['number']=input('请输入新的手机号')
            break
    else:
        print('该学员不存在')

def num4():    #查询学员信息
    global student
    d=input('你想查询的学员名称是：')
    for i in student:
        if d==i['name']:
            print('查询到的学员信息如下')
            print(f"姓名为:{i['name']},学号为{i['id']}.电话为:{i['number']}")
            break
    else:
        print('未查询到该学员信息')
def num5():
    global student
    print('姓名\t学号\t电话')
    for i in student:
        print(f"{i['name']}\t{i['id']}\t{i['number']}")

while True:
    need = input('输入你想要的功能：')
    if need=='添加学员':
        num1()
    elif need == '删除学员':
         num2()
    elif need == '修改学员信息':
         num3()
    elif need == '查询学员信息':
         num4()
         need = input('输入你想要的功能：')
    elif need == '显示所有学员信息':
         num5()
    elif need == '退出系统':
         e=input('确定要推出吗？yes or no')
         if e=='yes':
             break
         elif e=='no':
             continue
    else:
        print('输入功能有误')