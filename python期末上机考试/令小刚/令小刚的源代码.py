"""
名称：学生成绩处理与分析系统
作者：令小刚
功能：读取文件、处理数据、计算分析、输出到显示器和文件
日期：2026年1月5日  10:30 - 12:30
"""

# 输入文件名："scores.txt"
# 输出文件名："令小刚的计算结果.txt"

def get_grade(score):
    """根据分数返回等级"""
    if score >= 90:
        return "优秀"
    elif score >= 80:
        return "良好"
    elif score >= 70:
        return "中等"
    elif score >= 60:
        return "较差"
    else:
        return "极差"

def read_score_file(filename):
    """读取成绩文件，返回班级信息和学生列表"""
    students = []
    with open(filename, "r", encoding="utf-8") as f:
        # 第一行：班级名称和人数
        class_info = f.readline().strip().split(",")
        class_name = class_info[0]
        student_count = int(class_info[1])

        # 学生成绩
        for line in f:
            parts = line.strip().split(",")
            name, sid, py_score, math_score, phy_score = parts
            py_score = float(py_score)
            math_score = float(math_score)
            phy_score = float(phy_score)
            students.append({
                "name": name,
                "sid": sid,
                "py": py_score,
                "math": math_score,
                "phy": phy_score
            })
    return class_name, student_count, students

def calculate_student_avg(students):
    """计算每个学生的平均分和等级"""
    for s in students:
        avg = (s["py"] + s["math"] + s["phy"]) / 3
        s["avg"] = avg
        s["grade"] = get_grade(avg)

def calculate_subject_stats(students):
    """计算各科平均分、最高分、最低分"""
    py_scores = [s["py"] for s in students]
    math_scores = [s["math"] for s in students]
    phy_scores = [s["phy"] for s in students]

    return {
        "py": (sum(py_scores)/len(py_scores), max(py_scores), min(py_scores)),
        "math": (sum(math_scores)/len(math_scores), max(math_scores), min(math_scores)),
        "phy": (sum(phy_scores)/len(phy_scores), max(phy_scores), min(phy_scores))
    }

def find_extreme_students(students):
    """找出平均分最高和最低的学生"""
    max_student = max(students, key=lambda x: x["avg"])
    min_student = min(students, key=lambda x: x["avg"])
    return max_student, min_student

def run():
    """主函数"""
    print("=" * 40)
    print(" " * 10 + "学生成绩处理与分析系统")
    print("=" * 40 + "\n")

    # 读取文件
    class_name, student_count, students = read_score_file("scores.txt")

    # 计算平均分和等级
    calculate_student_avg(students)

    # 统计各科信息
    subject_stats = calculate_subject_stats(students)

    # 找出最高分/最低分学生
    max_student, min_student = find_extreme_students(students)

    # 生成输出内容
    output_lines = []
    output_lines.append("=" * 60)
    output_lines.append(f"{'班级成绩报表':^60}")
    output_lines.append("=" * 60)
    output_lines.append(f"{'班级':<10}{'人数':<10}")
    output_lines.append(f"{class_name:<10}{student_count:<10}")
    output_lines.append("-" * 60)
    output_lines.append(f"{'学号':<10}{'姓名':<8}{'Python':>8}{'数学':>8}{'物理':>8}{'平均分':>8}{'等级':>6}")
    output_lines.append("-" * 60)

    for s in students:
        output_lines.append(
            f"{s['sid']:<10}{s['name']:<8}{s['py']:>8.2f}{s['math']:>8.2f}{s['phy']:>8.2f}{s['avg']:>8.2f}{s['grade']:>6}"
        )

    output_lines.append("=" * 60)
    output_lines.append(f"{'成绩分析':^60}")
    output_lines.append("=" * 60)
    output_lines.append(f"{'科目':<10}{'平均分':>8}{'最高分':>8}{'最低分':>8}")
    output_lines.append("-" * 60)
    output_lines.append(f"{'Python':<10}{subject_stats['py'][0]:>8.2f}{subject_stats['py'][1]:>8.2f}{subject_stats['py'][2]:>8.2f}")
    output_lines.append(f"{'数学':<10}{subject_stats['math'][0]:>8.2f}{subject_stats['math'][1]:>8.2f}{subject_stats['math'][2]:>8.2f}")
    output_lines.append(f"{'物理':<10}{subject_stats['phy'][0]:>8.2f}{subject_stats['phy'][1]:>8.2f}{subject_stats['phy'][2]:>8.2f}")
    output_lines.append("-" * 60)
    output_lines.append(f"{'平均分最高':<10}{max_student['name']:<8}{max_student['sid']:<10}{max_student['avg']:>8.2f}")
    output_lines.append(f"{'平均分最低':<10}{min_student['name']:<8}{min_student['sid']:<10}{min_student['avg']:>8.2f}")
    output_lines.append("=" * 60)

    # 输出到屏幕
    print("\n".join(output_lines))

    # 输出到文件
    with open("令小刚的计算结果.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines))

if __name__ == "__main__":
    run()
