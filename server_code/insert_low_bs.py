import os, django, random, datetime
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dj2.settings')
django.setup()
from main.models import jiankangshuju

start_date = datetime.date(2026, 4, 23)
end_date = datetime.date(2026, 5, 21)
days = (end_date - start_date).days + 1

# doc001 追加1个低血糖患者
p1 = {"huanzhe":"P011","xingming":"马秀兰","xingbie":"女","nianling":"68","shengao":"155","tizhong":"50",
      "base_systolic":115,"base_diastolic":72,"base_xinlv":64,"base_xuetang":3,"base_danguchun":5,
      "jiuzhenkeshi":"内分泌科","jibingleixing":"低血糖症","xiyanshi":"无","yinjiushi":"无",
      "yundongpinlv":"每周1-2次","shuimianshizhang":"5-6","kangfupingfen":62.0}

# doc002 追加2个低血糖患者
p2a = {"huanzhe":"P012","xingming":"郑国栋","xingbie":"男","nianling":"72","shengao":"168","tizhong":"62",
       "base_systolic":110,"base_diastolic":70,"base_xinlv":60,"base_xuetang":3,"base_danguchun":5,
       "jiuzhenkeshi":"内分泌科","jibingleixing":"胰岛素过量","xiyanshi":"无","yinjiushi":"无",
       "yundongpinlv":"不规律","shuimianshizhang":"4-5","kangfupingfen":50.0}

p2b = {"huanzhe":"P013","xingming":"许丽萍","xingbie":"女","nianling":"45","shengao":"160","tizhong":"48",
       "base_systolic":105,"base_diastolic":68,"base_xinlv":62,"base_xuetang":3,"base_danguchun":4,
       "jiuzhenkeshi":"内分泌科","jibingleixing":"糖尿病用药后低血糖","xiyanshi":"无","yinjiushi":"偶尔",
       "yundongpinlv":"每周2-3次","shuimianshizhang":"6-7","kangfupingfen":70.0}

all_p = [
    (p1, "doc001", "张医生"),
    (p2a, "doc002", "李医生"),
    (p2b, "doc002", "李医生"),
]

for base, doctor_account, doctor_name in all_p:
    for day_offset in range(days):
        current_date = start_date + datetime.timedelta(days=day_offset)
        addtime = current_date.strftime("%Y-%m-%d") + f" {random.randint(8,17):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"

        systolic = base["base_systolic"] + random.randint(-3, 3)
        diastolic = base["base_diastolic"] + random.randint(-2, 2)
        xinlv = base["base_xinlv"] + random.randint(-2, 2)
        # 低血糖：血糖在 2.5 ~ 3.8 之间波动
        xuetang = base["base_xuetang"] + random.randint(-1, 1)
        xuetang = max(2.2, min(3.8, xuetang))
        danguchun = base["base_danguchun"] + random.randint(-1, 1)
        tizhong = int(base["tizhong"]) + random.randint(-1, 1)

        jiankangshuju.objects.create(
            huanzhe=base["huanzhe"],
            xingming=base["xingming"],
            xingbie=base["xingbie"],
            nianling=base["nianling"],
            shengao=base["shengao"],
            tizhong=str(tizhong),
            xueyashousuoya=str(systolic),
            xueyashuzhangya=str(diastolic),
            xinlv=xinlv,
            xuetangzhi=int(xuetang),
            danguchun=danguchun,
            jiuzhenkeshi=base["jiuzhenkeshi"],
            jibingleixing=base["jibingleixing"],
            xiyanshi=base["xiyanshi"],
            yinjiushi=base["yinjiushi"],
            yundongpinlv=base["yundongpinlv"],
            shuimianshizhang=base["shuimianshizhang"],
            kangfupingfen=base["kangfupingfen"],
            zhuanjia_id=doctor_account,
            zhuanjia_name=doctor_name,
            addtime=addtime,
        )
    print(f"已插入 {base['xingming']}({base['huanzhe']}) {days}条低血糖记录")

print("低血糖数据追加完成！")
