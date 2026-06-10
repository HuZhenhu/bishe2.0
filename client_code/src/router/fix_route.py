import re

with open('index.js', 'r', encoding='utf-8') as f:
    content = f.read()

# 要替换的旧文本模式（包含制表符和换行符）
old_pattern = r'\t\t\t, {\n\t\t\t\tpath: "patientAnalysisDetail",\n\t\t\t\tcomponent: \(\)=>import\("@/views/pages/patientAnalysis/detail"\)\n\t\t\t}'

# 新文本
new_text = '\t\t, {\n\t\t\tpath: \'patientAnalysisDetail\',\n\t\t\tcomponent: ()=>import(\'@/views/pages/patientAnalysis/detail\')\n\t\t}'

# 执行替换
new_content = re.sub(old_pattern, new_text, content, flags=re.DOTALL)

with open('index.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print('替换完成')
