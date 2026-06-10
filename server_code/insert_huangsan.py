import os, django, random, datetime
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dj2.settings')
django.setup()
from main.models import jiankangshuju

# 黄俊涛：高危患者，doc001
# 生成一天24小时的逐时数据，让1天趋势图有明显波动
base_date = datetime.date(2026, 5, 20)

# 24小时的血压/血糖波动规律（模拟真实生理节律）
# 凌晨2-4点血压最低，早上6-8点血压飙升（晨峰），下午2-4点次高峰
hourly_profile = {
    0:  {"bp_sys": 118, "bp_dia": 72, "bs": 6, "hr": 58},
    1:  {"bp_sys": 115, "bp_dia": 70, "bs": 6, "hr": 56},
    2:  {"bp_sys": 112, "bp_dia": 68, "bs": 5, "hr": 55},
    3:  {"bp_sys": 110, "bp_dia": 65, "bs": 5, "hr": 54},
    4:  {"bp_sys": 112, "bp_dia": 67, "bs": 5, "hr": 55},
    5:  {"bp_sys": 120, "bp_dia": 75, "bs": 6, "hr": 60},
    6:  {"bp_sys": 145, "bp_dia": 92, "bs": 8, "hr": 72},
    7:  {"bp_sys": 162, "bp_dia": 100, "bs": 10, "hr": 80},  # 晨峰高血压
    8:  {"bp_sys": 158, "bp_dia": 98, "bs": 9, "hr": 78},
    9:  {"bp_sys": 150, "bp_dia": 95, "bs": 8, "hr": 75},
    10: {"bp_sys": 148, "bp_dia": 93, "bs": 7, "hr": 73},
    11: {"bp_sys": 152, "bp_dia": 95, "bs": 7, "hr": 74},
    12: {"bp_sys": 155, "bp_dia": 96, "bs": 9, "hr": 76},   # 午饭后血糖升
    13: {"bp_sys": 158, "bp_dia": 98, "bs": 10, "hr": 77},
    14: {"bp_sys": 155, "bp_dia": 96, "bs": 8, "hr": 75},
    15: {"bp_sys": 150, "bp_dia": 94, "bs": 7, "hr": 73},
    16: {"bp_sys": 148, "bp_dia": 92, "bs": 7, "hr": 72},
    17: {"bp_sys": 145, "bp_dia": 90, "bs": 7, "hr": 71},
    18: {"bp_sys": 148, "bp_dia": 92, "bs": 9, "hr": 73},   # 晚饭后
    19: {"bp_sys": 152, "bp_dia": 95, "bs": 10, "hr": 75},
    20: {"bp_sys": 145, "bp_dia": 90, "bs": 8, "hr": 72},
    21: {"bp_sys": 138, "bp_dia": 85, "bs": 7, "hr": 68},
    22: {"bp_sys": 130, "bp_dia": 80, "bs": 6, "hr": 63},
    23: {"bp_sys": 125, "bp_dia": 78, "bs": 6, "hr": 60},
}

# 再生成前后几天的数据（让30天趋势也有内容）
start_date = datetime.date(2026, 4, 23)
end_date = datetime.date(2026, 5, 21)
days = (end_date - start_date).days + 1

# 高危患者基础值
base = {
    "huanzhe": "P015",
    "xingming": "黄俊涛",
    "xingbie": "男",
    "nianling": "65",
    "shengao": "170",
    "tizhong": "88",
    "xinlv": 76,
    "danguchun": 7,
    "jiuzhenkeshi": "心内科",
    "jibingleixing": "高血压3级合并糖尿病",
    "xiyanshi": "有",
    "yinjiushi": "偶尔",
    "yundongpinlv": "不规律",
    "shuimianshizhang": "4-5",
    "kangfupingfen": 45.0,
}

count = 0
for day_offset in range(days):
    current_date = start_date + datetime.timedelta(days=day_offset)

    if current_date == base_date:
        # 特殊日：生成24小时逐时数据
        for hour in range(24):
            p = hourly_profile[hour]
            systolic = p["bp_sys"] + random.randint(-3, 3)
            diastolic = p["bp_dia"] + random.randint(-2, 2)
            xuetang = p["bs"] + random.randint(-1, 1)
            xuetang = max(4, min(12, xuetang))
            hr = p["hr"] + random.randint(-2, 2)
            tizhong = 88.0 + random.uniform(-0.3, 0.3)

            addtime = current_date.strftime("%Y-%m-%d") + f" {hour:02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"
            jiankangshuju.objects.create(
                huanzhe=base["huanzhe"], xingming=base["xingming"], xingbie=base["xingbie"],
                nianling=base["nianling"], shengao=base["shengao"], tizhong=str(round(tizhong, 1)),
                xueyashousuoya=str(systolic), xueyashuzhangya=str(diastolic),
                xinlv=hr, xuetangzhi=xuetang, danguchun=base["danguchun"],
                jiuzhenkeshi=base["jiuzhenkeshi"], jibingleixing=base["jibingleixing"],
                xiyanshi=base["xiyanshi"], yinjiushi=base["yinjiushi"],
                yundongpinlv=base["yundongpinlv"], shuimianshizhang=base["shuimianshizhang"],
                kangfupingfen=base["kangfupingfen"],
                zhuanjia_id="doc001", zhuanjia_name="张医生",
                addtime=addtime,
            )
            count += 1
        print(f"  {current_date} 生成24条逐时数据")
    else:
        # 普通日：1条记录
        addtime = current_date.strftime("%Y-%m-%d") + f" {random.randint(8,17):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"
        systolic = 155 + random.randint(-8, 8)
        diastolic = 96 + random.randint(-5, 5)
        xuetang = 9 + random.randint(-2, 2)
        xuetang = max(7, min(12, xuetang))
        hr = 76 + random.randint(-4, 4)
        tizhong = 88.0 + random.uniform(-0.5, 0.5)

        jiankangshuju.objects.create(
            huanzhe=base["huanzhe"], xingming=base["xingming"], xingbie=base["xingbie"],
            nianling=base["nianling"], shengao=base["shengao"], tizhong=str(round(tizhong, 1)),
            xueyashousuoya=str(systolic), xueyashuzhangya=str(diastolic),
            xinlv=hr, xuetangzhi=xuetang, danguchun=base["danguchun"],
            jiuzhenkeshi=base["jiuzhenkeshi"], jibingleixing=base["jibingleixing"],
            xiyanshi=base["xiyanshi"], yinjiushi=base["yinjiushi"],
            yundongpinlv=base["yundongpinlv"], shuimianshizhang=base["shuimianshizhang"],
            kangfupingfen=base["kangfupingfen"],
            zhuanjia_id="doc001", zhuanjia_name="张医生",
            addtime=addtime,
        )
        count += 1

print(f"\n黄俊涛数据插入完成，共 {count} 条")
print(f"  5/20: 24条逐时数据（晨峰高血压+餐后高血糖）")
print(f"  其他: {days-1}条每日数据（高危水平）")
print(f"  风险等级: 高危（收缩压>150 + 血糖>8 + BMI>30）")
