import copy
from itertools import combinations

# class Cell:
#     def __init__(self, name, idx):
#         self.name = name
#         self.idx = idx
#
#     def value(self):
#         return arr[self.idx]
#
#     def pos(self):
#         # 行列解析
#         col = self.name[0]            # 'a','b','c'
#         row = int(self.name[1])       # 1,2,3
#         return col, row
#
#     def __repr__(self):
#         return self.name
#
#     # ===== 运算 =====
#     def __add__(self, other):
#         return self.value() + get_val(other)
#
#     def __radd__(self, other):
#         return other + self.value()
#
#     def __eq__(self, other):
#         return self.value() == get_val(other)
#
#     def __gt__(self, other):
#         return self.value() > get_val(other)
#
#     def __lt__(self, other):
#         return self.value() < get_val(other)
#
#     # 🔥 核心：区间
#     def __sub__(self, other):
#         return make_range(self, other)
#
# # ===== Range 类 =====
# class Range:
#     def __init__(self, cells):
#         self.cells = cells
#
#     def value(self):
#         return t_sum(c.value() for c in self.cells)
#
#     def __repr__(self):
#         return " + ".join(str(c) for c in self.cells)
#
#     def __add__(self, other):
#         return self.value() + get_val(other)
#
#     def __radd__(self, other):
#         return other + self.value()
#
#     def __eq__(self, other):
#         return self.value() == get_val(other)
#
#     def __gt__(self, other):
#         return self.value() > get_val(other)
#
#     def __lt__(self, other):
#         return self.value() < get_val(other)
#
# # ===== 工具函数 =====
# def get_val(x):
#     if isinstance(x, Cell) or isinstance(x, Range):
#         return x.value()
#     return x
#
#
# def make_range(c1: Cell, c2: Cell):
#     col1, row1 = c1.pos()
#     col2, row2 = c2.pos()
#
#     cells_list = []
#
#     # 横向
#     if row1 == row2:
#         r = row1
#         start, end = sorted([col1, col2])
#         for c in range(ord(start), ord(end) + 1):
#             cells_list.append(cells[f"{chr(c)}{r}"])
#
#     # 纵向
#     elif col1 == col2:
#         c = col1
#         start, end = sorted([row1, row2])
#         for r in range(start, end + 1):
#             cells_list.append(cells[f"{c}{r}"])
#
#     else:
#         raise ValueError("只支持同一行或同一列")
#
#     return Range(cells_list)
#
#
# cells = {}
# names = [
#     "a1","b1","c1","d1",
#     "a2","b2","c2","d2",
#     "a3","b3","c3","d3",
#     "a4","b4","c4","d4",
#     "a5","b5","c5","d5"
# ]
#
# for i, name in enumerate(names):
#     cells[name] = Cell(name, i)
#
# # 快捷变量
# a1,b1,c1,d1 = cells["a1"],cells["b1"],cells["c1"],cells["d1"]
# a2,b2,c2,d2 = cells["a2"],cells["b2"],cells["c2"],cells["d2"]
# a3,b3,c3,d3 = cells["a3"],cells["b3"],cells["c3"],cells["d3"]
# a4,b4,c4,d4 = cells["a4"],cells["b4"],cells["c4"],cells["d4"]
# a5,b5,c5,d5 = cells["a5"],cells["b5"],cells["c5"],cells["d5"]


dirs = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
"""
arr = [-1, -1, -1, -1,
       -1, -1, -1, -1,
       -1, -1, -1, -1,
       -1, -1, -1, -1,
       -1, -1, -1, -1]
"""
arr = [1, 1, 0, 0,
       1, 0, 1, 1,
       0, 1, 0, 0,
       1, 1, 1, 1,
       0, 1, -1, -0]
old = set()
res = []


def check():
    if analysis([
        "~a1==2",
        "b1+b2==1",
        "b1-b5==4",
        "a1-a5!=4",
        "c1-c5!=4",
        "d1-d5!=4",
        "b1-d1==1 or b1-d1==3",
        "a1-d1==2",
        "~c4==odd",
        "~c1==3",
        "d1+d2==1",
        "~c3==6",
        "edge==8",
        "b1+d1+d2==2",
        "a1-d1==a5-d5"
    ]):
        res.append(copy.copy(arr))

def org():
    for i in range(20):
        if i in old:
            continue
        t_sum = 0
        for j in range(len(res)):
            t_sum += res[j][i]
        if t_sum == 0:
            print(chr((i % 4) + 65), (i // 4) + 1, " innocent", sep="")
            arr[i] = 0
        elif t_sum == len(res):
            print(chr((i % 4) + 65), (i // 4) + 1, " criminal", sep="")
            arr[i] = 1
    print("arr = [", end="")
    for i in range(0, len(arr), 4):
        if i != 0:
            print("       ", end="")
        print(str(arr[i:i + 4]).replace('[', '').replace(']', ''), end="")
        if i != 16:
            print(",")
        else:
            print("]")



def n_choose_k_binary(n, k):
    result = []
    for comb in combinations(range(n), k):
        arr = [0] * n
        for i in comb:
            arr[i] = 1
        result.append(arr)
    return result



def analysis_exist(amount, tar, cond):
    if len(tar) == 1 and tar[0] == 'r':
        temp = "("
        for comb in n_choose_k_binary(5, amount):
            temp += "("
            for i, c in enumerate(comb):
                if c == 0:
                    temp += ("not a" + str(i + 1) + '-d' + str(i + 1) + cond)
                else:
                    temp += ("a" + str(i + 1) + '-d' + str(i + 1) + cond)
                temp += ' and '
            temp = temp[:-5]
            temp += ') or '
        temp = temp[:-4]
        temp += ')'
    elif len(tar) == 1 and tar[0] == 'c':
        temp = "("
        for comb in n_choose_k_binary(4, amount):
            temp += "("
            for i, c in enumerate(comb):
                if c == 0:
                    temp += ("not " + chr(i + 97) + '1-' + chr(i + 97) + '5' + cond)
                else:
                    temp += (chr(i + 97) + '1-' + chr(i + 97) + '5' + cond)
                temp += ' and '
            temp = temp[:-5]
            temp += ') or '
        temp = temp[:-4]
        temp += ')'
    else:
        temp = "("
        for comb in n_choose_k_binary(len(tar), amount):
            temp += "("
            for i, c in enumerate(comb):
                if c == 0:
                    temp += "not " + tar[i] + cond
                else:
                    temp += tar[i] + cond
                temp += ' and '
            temp = temp[:-5]
            temp += ') or '
        temp = temp[:-4]
        temp += ')'
    return temp


def analysis(conds):
    flag = True
    for cond in conds:
        if "all" in cond:
            t_sum = sum(arr)
            cond = cond.replace("all", str(t_sum))
        if "edge" in cond:
            t_sum = arr[0] + arr[1] + arr[2] + arr[3] + arr[4] + arr[7] + arr[8] + arr[11] + arr[12] + arr[15] + arr[
                16] + arr[17] + arr[18] + arr[19]
            cond = cond.replace("edge", str(t_sum))
        if 'odd' in cond:
            tar = cond[:cond.find('=')]
            cond = tar + "==1 or " + tar + "==3 or " + tar + "==5 or " + tar + "==7 or " + tar + "==9 or " + tar + "==11 or " + tar + "==13 or " + tar + "==15 or " + tar + "==17 or " + tar + "==19 or " + tar + "==0"
        if 'even' in cond:
            tar = cond[:cond.find('=')]
            cond = tar + "==2 or " + tar + "==4 or " + tar + "==6 or " + tar + "==8 or " + tar + "==10 or " + tar + "==12 or " + tar + "==14 or " + tar + "==16 or " + tar + "==18 or " + tar + "==20 or " + tar + "==0"
        if 'e' in cond:
            if "or" in cond:
                cond = cond.split(" or ")
                temp = []
                for co in cond:
                    amount = int(co[co.find('(') + 1])
                    tar = co[co.find(',') + 1:co.find(')')].split(",")
                    c = co[co.find(')') + 1:]
                    temp.append(analysis_exist(amount, tar, c))
                cond = ' or '.join(temp)
                print(cond)
            else:
                amount = int(cond[cond.find('(') + 1])
                tar = cond[cond.find(',') + 1:cond.find(')')].split(",")
                c = cond[cond.find(')') + 1:]
                cond = analysis_exist(amount, tar, c)
        if '~' in cond:
            positions = [i for i, ch in enumerate(cond) if ch == '~']
            subs = [cond[i:i + 3] for i in positions]
            for sub in subs:
                tar = sub[1:]
                coor = (ord(tar[0]) - 97, int(tar[1]) - 1)
                t_sum = 0
                for dir in dirs:
                    dx = dir[0]
                    dy = dir[1]
                    x = coor[0]
                    y = coor[1]
                    nx = x + dx
                    ny = y + dy
                    if 0 <= nx <= 3 and 0 <= ny <= 4:
                        t_sum += arr[ny * 4 + nx]
                cond = cond.replace(sub, str(t_sum))
        if '-' in cond:
            positions = [i for i, ch in enumerate(cond) if ch == '-']
            subs = [cond[i - 2:i + 3] for i in positions]
            for sub in subs:
                tar1 = sub[0:2]
                tar2 = sub[3:]
                t_sum = 0
                if tar1[0] == tar2[0]:
                    for i in range(int(tar1[1]) - 1, int(tar2[1])):
                        t_sum += arr[i * 4 + (ord(tar1[0]) - 97)]
                elif tar1[1] == tar2[1]:
                    for i in range(ord(tar1[0]) - 97, ord(tar2[0]) - 97 + 1):
                        t_sum += arr[(int(tar1[1]) - 1) * 4 + i]
                cond = cond.replace(sub, str(t_sum))
        if any(ch in cond for ch in "abcd"):
            if 'and' in cond:
                cond = cond.replace('and', '&&')
            positions = [i for i, ch in enumerate(cond) if ch in "abcd"]
            subs = [cond[i:i + 2] for i in positions]
            for sub in subs:
                cond = cond.replace(sub, str(arr[(int(sub[1]) - 1) * 4 + (ord(sub[0]) - 97)]))
            if '&&' in cond:
                cond = cond.replace('&&', 'and')
        if not eval(cond):
            return False
    return True


def backtrack(i):
    if i == 20:
        check()
    else:
        if arr[i] == -1:
            arr[i] = 0
            backtrack(i + 1)
            arr[i] = -1

            arr[i] = 1
            backtrack(i + 1)
            arr[i] = -1
        else:
            backtrack(i + 1)


for i, e in enumerate(arr):
    if e != -1:
        old.add(i)
backtrack(0)
org()


