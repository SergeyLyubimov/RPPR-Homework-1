from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/add/{a}/{b}")
async def add(a: int, b: int):
    return {"result": a + b}

@app.get("/mul/{a}/{b}")
async def mul(a: int, b: int):
    return {"result": a * b}

@app.get("/sub/{a}/{b}")
async def sub(a: int, b: int):
    return {"result": a - b}

@app.get("/div/{a}/{b}")
async def div(a: int, b: int):
    if b == 0:
        return {"result": 'nan'}
    return {"result": a / b}

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def order_of_operations(l:list):
    p_level = 0
    operations = []
    for i in range(len(l)):
        c = l[i]
        if c == '(':
            p_level += 1
        elif c == ')':
            p_level -= 1
        elif not is_number(c):
            operations.append((c, p_level, i))
    sort_order = {'*': 1, '/': 1, '+': 0, '-': 0}
    operations.sort(key=lambda o: (o[1], sort_order[o[0]]), reverse=True)
    return operations

@app.get("/eval/{string:path}")
async def eval(string: str):
    string = string.replace(' ', '')

    l = []
    lnum = ''
    for c in string:
        if c in ['(', ')', '*', '/', '+', '-']:
            if lnum:
                l.append(float(lnum))
            l.append(c)
            lnum = ''
        else:
            lnum += c

    if lnum:
        l.append(float(lnum))

    while len(l) > 1:
        operations = order_of_operations(l)
        o = operations[0]
        num = 0

        match o[0]:
            case '*':
                num = l[o[2] - 1] * l[o[2] + 1]
            case '/':
                num = l[o[2] - 1] / l[o[2] + 1]
            case '+':
                num = l[o[2] - 1] + l[o[2] + 1]
            case '-':
                num = l[o[2] - 1] - l[o[2] + 1]

        l[(o[2] - 1):(o[2] + 2)] = [num]

        for i in range(len(l)):
            if i < len(l):
                c = l[i]
                if c == '(':
                    if l[i+2] == ')':
                        l[i:i+3] = [l[i+1]]

    return {'result': l[0]}