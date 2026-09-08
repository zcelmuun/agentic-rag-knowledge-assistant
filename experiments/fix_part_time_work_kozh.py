import json

with open("data/chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

old_korean_table = """r 허용시간  
 
과정구분
학년
한국어능력 
(TOPIK, KIIP, 세종학당)
허용시간
주중(월~금)
주말, 방학기간
학부
1~2 학년
3급 상당
×
10시간
○
30시간
무제한
3~4 학년
4급 상당
×
10시간
○
30시간
무제한
석사, 박사
무관
4급 상당
×
15시간
○
35시간
무제한"""

new_korean_table = """r 허용시간

참고: "×"와 "○" 기호는 필요한 TOPIK/KIIP 한국어 능력 등급 충족 여부를 나타냅니다.
"×" = 한국어 능력 미충족, "○" = 한국어 능력 충족. 표의 구조상 "×" 시간 제한은
주중과 주말을 합산한 주간 전체에 적용되며, "○" 시간 제한은 주중에만 적용되고
주말/방학 기간은 시간 제한이 없습니다.

학부 1~2학년 (TOPIK/KIIP 3급 상당 필요):
- 한국어 능력 미충족(×): 주간 총 10시간 (주중과 주말 합산)
- 한국어 능력 충족(○): 주중 최대 30시간; 주말 및 방학 기간 무제한

학부 3~4학년 (TOPIK/KIIP 4급 상당 필요):
- 한국어 능력 미충족(×): 주간 총 10시간 (주중과 주말 합산)
- 한국어 능력 충족(○): 주중 최대 30시간; 주말 및 방학 기간 무제한

석사·박사 (TOPIK/KIIP 4급 상당 필요):
- 한국어 능력 미충족(×): 주간 총 15시간 (주중과 주말 합산)
- 한국어 능력 충족(○): 주중 최대 35시간; 주말 및 방학 기간 무제한"""

old_chinese_table = """r 及许可时间
大学类型
学年
韩国语能力水平
(TOPIK或者KIIP或者SKA)
许可时间
周中
(周一到周五)
周末，放假时间
大学课程
1∼2年级
3级
X
10小时
O
30小时
无限制
3∼4年级
4级
X
10小时
O
30小时
无限制
硕/博课程
无关
4级
X
15小时
O
35小时
无限制"""

new_chinese_table = """r 及许可时间

注：符号"X"和"O"表示是否达到所需的TOPIK/KIIP韩语能力等级。"X" = 未达到韩语
能力要求，"O" = 已达到韩语能力要求。根据表格结构，"X"对应的时间限制适用于
周中和周末合计的一周总时长，而"O"对应的时间限制仅适用于周中，周末和假期
期间不限时。

本科1~2年级（需TOPIK/KIIP 3级水平）：
- 未达到韩语能力要求(X)：每周总计10小时（周中和周末合计）
- 已达到韩语能力要求(O)：周中最多30小时；周末及假期不限时

本科3~4年级（需TOPIK/KIIP 4级水平）：
- 未达到韩语能力要求(X)：每周总计10小时（周中和周末合计）
- 已达到韩语能力要求(O)：周中最多30小时；周末及假期不限时

硕士、博士（需TOPIK/KIIP 4级水平）：
- 未达到韩语能力要求(X)：每周总计15小时（周中和周末合计）
- 已达到韩语能力要求(O)：周中最多35小时；周末及假期不限时"""

for chunk in chunks:
    if chunk["language"] == "korean" and chunk["section_number"] == "10":
        if old_korean_table in chunk["text"]:
            chunk["text"] = chunk["text"].replace(old_korean_table, new_korean_table)
            print("Successfully replaced Korean table text.")
        else:
            print("WARNING: Korean old_table_text not found exactly.")

    if chunk["language"] == "chinese" and chunk["section_number"] == "10":
        if old_chinese_table in chunk["text"]:
            chunk["text"] = chunk["text"].replace(old_chinese_table, new_chinese_table)
            print("Successfully replaced Chinese table text.")
        else:
            print("WARNING: Chinese old_table_text not found exactly.")

with open("data/chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print("Saved chunks.json.")