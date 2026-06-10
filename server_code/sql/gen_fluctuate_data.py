import random
from datetime import datetime

random.seed(2026)

last_names = list('张王李赵刘陈杨黄周吴徐孙马朱胡郭何高林罗梁宋郑谢韩唐冯于董萧程曹袁邓许傅沈曾彭吕苏卢蒋蔡贾丁魏薛叶阎余潘杜戴夏钟江田任姜范方石姚谭廖邹熊金陆郝孔白崔康毛邱秦江史顾侯邵孟龙万段雷钱汤尹黎易常武乔贺赖龚文')
male_given = list('伟强磊军勇杰涛明超刚飞斌波宁浩亮健志辉鑫坤翔博毅恒睿晨旭阳锋')
female_given = ['芳','静','敏','丽','秀英','红','玲','娟','艳','霞','梅','雪','慧','琳','燕','婷','倩','颖','洁','莉','萍','蓉','瑶','佳','欣','怡','淑','婉','雯']

departments = ['心内科','内分泌科','骨科','妇科','神经内科','呼吸内科','消化内科','皮肤科','眼科','泌尿外科']
diseases_map = {
    '心内科': ['高血压','冠心病','心律失常','心力衰竭','心肌炎'],
    '内分泌科': ['糖尿病','甲亢','甲减','甲状腺结节','痛风'],
    '骨科': ['骨折','腰椎间盘突出','骨关节炎','肩周炎','扭伤'],
    '妇科': ['月经不调','宫颈炎','子宫肌瘤','多囊卵巢','常规体检'],
    '神经内科': ['偏头痛','眩晕症','失眠','神经衰弱','焦虑症'],
    '呼吸内科': ['支气管炎','肺炎','哮喘','慢阻肺','支气管扩张'],
    '消化内科': ['胃炎','胃溃疡','胃食管反流','胆囊炎','脂肪肝'],
    '皮肤科': ['湿疹','荨麻疹','过敏性皮炎','痤疮','银屑病'],
    '眼科': ['结膜炎','近视复查','白内障','青光眼','干眼症'],
    '泌尿外科': ['肾结石','尿路感染','前列腺炎','膀胱炎','血尿'],
}
doctor_pool = [
    ('Z001','李建国'), ('Z002','赵明辉'), ('Z003','王志强'), ('Z004','孙丽华'),
    ('Z005','周文斌'), ('Z006','吴海燕'), ('Z007','郑大伟'), ('Z008','林志刚'),
    ('Z009','胡雪梅'), ('Z010','陈晓东'), ('Z011','刘德华'), ('Z012','张学友'),
]

# 每月基础量 + 波动权重（模拟季节性、节日、疫情等）
# 权重越大，该月生成的数据越多
month_weight = {
    (2025, 1): 1.8,   # 冬季流感高峰
    (2025, 2): 2.2,   # 春节后就诊高峰
    (2025, 3): 1.5,
    (2025, 4): 1.0,   # 春季平稳
    (2025, 5): 0.8,   # 五一前低谷
    (2025, 6): 1.2,   # 夏季开始
    (2025, 7): 1.6,   # 暑期就诊多
    (2025, 8): 1.4,
    (2025, 9): 0.9,   # 秋季平稳
    (2025, 10): 0.7,  # 国庆低谷
    (2025, 11): 1.3,  # 入冬上升
    (2025, 12): 2.0,  # 冬季高峰
    (2026, 1): 2.5,   # 年初最高峰
    (2026, 2): 1.1,   # 春节后回落
}

# 月份内日期分布权重（月初/月末多，月中波动）
def day_weight(day, total_days):
    """月初和月末就诊多，周中比周末多"""
    base = 1.0
    if day <= 5:
        base += 0.6   # 月初集中就诊
    elif day >= total_days - 3:
        base += 0.4   # 月末赶进度
    elif day in [6, 7, 13, 14, 20, 21, 27, 28]:
        base -= 0.3   # 周末减少
    return base

def rand_name(gender):
    return random.choice(last_names) + random.choice(male_given if gender == '男' else female_given)

def rand_date(year, month):
    if month == 12:
        nd = datetime(year + 1, 1, 1)
    else:
        nd = datetime(year, month + 1, 1)
    days = (nd - datetime(year, month, 1)).days
    # 加权随机选日期
    weights = [day_weight(d, days) for d in range(1, days + 1)]
    day = random.choices(range(1, days + 1), weights=weights, k=1)[0]
    hour = random.choices(
        [8,9,10,11,13,14,15,16],
        weights=[1.5,2,2.5,1.5,2,2.5,1.5,1], k=1
    )[0]
    return datetime(year, month, day, hour, random.randint(0, 59), 0)

def rand_record():
    gender = random.choice(['男','女'])
    age = random.randint(18, 78)
    dept = random.choice(departments)
    disease = random.choice(diseases_map[dept])
    visit = random.choice(['门诊','急诊','住院']) if dept != '骨科' else random.choice(['门诊','急诊'])

    height = random.randint(155, 188) if gender == '男' else random.randint(148, 172)
    weight = random.randint(45, 100)
    bp_high = random.randint(95, 165)
    bp_low = random.randint(55, 105)
    hr = random.randint(52, 98)
    blood_sugar = round(random.uniform(3.0, 12.0), 1)
    cholesterol = random.randint(120, 280)
    pulse = hr + random.randint(-5, 5)
    steps = random.randint(800, 15000)
    sleep = random.choice([str(x) for x in range(4, 9)])
    exercise = random.choice(['每天','每周5次','每周3次','每周2次','每周1次','不运动'])
    smoke = random.choice(['是','否','偶尔'])
    drink = random.choice(['经常','偶尔','否'])
    allergy = random.choice(['无','花粉','海鲜','药物','粉尘','尘螨','无','无'])
    family_history = random.choice(['无','高血压','糖尿病','心脏病','无','无','无'])
    cost = random.choice([150,200,250,280,300,320,350,380,400,420,450,480,520,580,650,800,1200,1500,
                          3500,4200,5200,6800,7800,8500,9200,11000,13500,15000])
    recovery = round(random.uniform(45, 98), 1)
    lipid = random.choice(['正常','偏高','偏低','正常','正常'])
    doc = random.choice(doctor_pool)

    return {
        'gender': gender, 'age': str(age), 'height': str(height), 'weight': str(weight),
        'bp_high': str(bp_high), 'bp_low': str(bp_low), 'hr': hr,
        'bs': blood_sugar, 'chol': cholesterol, 'pulse': pulse, 'steps': str(steps),
        'dept': dept, 'visit': visit, 'disease': disease,
        'smoke': smoke, 'drink': drink, 'exercise': exercise,
        'sleep': sleep, 'allergy': allergy, 'family': family_history,
        'cost': str(cost), 'recovery': recovery,
        'doc_id': doc[0], 'doc_name': doc[1], 'lipid': lipid,
    }

months = []
for y in [2025, 2026]:
    for m in range(1, 13):
        if y == 2026 and m > 2:
            break
        months.append((y, m))

lines = []
lines.append("-- jiankangshuju 测试数据（2025年1月 ~ 2026年2月）")
lines.append("-- 带季节性波动：冬春高峰、节假日低谷、月初月末集中")
lines.append("")

pid = 1
total = 0
for y, m in months:
    weight = month_weight.get((y, m), 1.0)
    # 基础 35 条，按权重缩放，加随机扰动
    base = int(35 * weight)
    count = max(15, base + random.randint(-5, 8))

    records = []
    used_pids = set()
    for _ in range(count):
        while True:
            dt = rand_date(y, m)
            pid_str = f'P{dt.strftime("%Y%m%d")}{pid:04d}'
            if pid_str not in used_pids:
                used_pids.add(pid_str)
                break
            pid += 1
        d = rand_record()
        name = rand_name(d['gender'])
        rec = (
            f"('{pid_str}', '{dt.strftime('%Y-%m-%d %H:%M:%S')}', "
            f"'{name}', '{d['gender']}', '{d['age']}', '{d['height']}', '{d['weight']}', "
            f"'{d['bp_high']}', '{d['bp_low']}', {d['hr']}, {d['bs']}, {d['chol']}, "
            f"'{d['dept']}', '{d['visit']}', '{d['disease']}', "
            f"'{d['smoke']}', '{d['drink']}', '{d['exercise']}', '{d['sleep']}', "
            f"'{d['allergy']}', '{d['family']}', '{d['cost']}', {d['recovery']}, "
            f"'{d['doc_id']}', '{d['doc_name']}', '{d['lipid']}', {d['pulse']}, '{d['steps']}')"
        )
        records.append(rec)
        pid += 1

    lines.append(f"-- ===== {y}年{m}月 ({count}条, 权重{weight}) =====")
    lines.append("INSERT INTO `jiankangshuju` (`huanzhe`, `addtime`, `xingming`, `xingbie`, `nianling`, `shengao`, `tizhong`, `xueyashousuoya`, `xueyashuzhangya`, `xinlv`, `xuetangzhi`, `danguchun`, `jiuzhenkeshi`, `jiuzhenleixing`, `jibingleixing`, `xiyanshi`, `yinjiushi`, `yundongpinlv`, `shuimianshizhang`, `guominshi`, `jiazubingshi`, `yiliaofeiyong`, `kangfupingfen`, `zhuanjia_id`, `zhuanjia_name`, `xuezhi`, `maibo`, `bushu`) VALUES")
    for i, rec in enumerate(records):
        comma = ',' if i < len(records) - 1 else ';'
        lines.append(rec + comma)
    lines.append("")
    total += count

lines.insert(3, f"-- 总计 {total} 条记录")
lines.append(f"-- 生成完毕，共 {total} 条")

with open('insert_fluctuate_data.sql', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

# 打印月度统计
print(f"共生成 {total} 条 -> insert_fluctuate_data.sql")
print("\n月度数据量分布：")
idx = 0
for y, m in months:
    w = month_weight.get((y, m), 1.0)
    base = int(35 * w)
    c = max(15, base + random.randint(-5, 8))
    bar = '█' * int(c / 2)
    print(f"  {y}-{m:02d}: {c:3d} 条 {bar}")
    idx += 1
