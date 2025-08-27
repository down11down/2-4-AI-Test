import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1) 데이터 만들기
np.random.seed(0)

n = 60  # 학생 수
classes = np.random.choice(["A", "B", "C"], size=n)
scores = np.random.randint(50, 101, size=n)  # 50~100 사이로 점수 랜덤 생

students_df = pd.DataFrame({
    "class": classes,
    "math_score": scores
})

print("학생의 시험 점수 데이터 예시:")
print(students_df.head(), "\n")

# 2) 그래프 시각화
# (1) 막대그래프 - 반별 평균 점수
avg_by_class = students_df.groupby("class")["math_score"].mean().sort_index()
avg_by_class.plot(kind="bar")
plt.title("Average Math Score by Class")
plt.xlabel("Class")
plt.ylabel("Average Score")
plt.show()

# (2) 히스토그램 - 전체 점수 분포
plt.hist(students_df["math_score"], bins=15)
plt.title("Histogram of Math Scores")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.show()

# (3) 원그래프 - 반별 학생 수 비율
class_counts = students_df["class"].value_counts()
plt.pie(class_counts, labels=class_counts.index, autopct="%1.1f%%", startangle=90)
plt.title("Class Distribution")
plt.show()

# (4) 선그래프 - 학생 점수 순서대로
plt.plot(sorted(students_df["math_score"]))
plt.title("Student Scores in Order")
plt.xlabel("Student Index (sorted)")
plt.ylabel("Score")
plt.show()

# (5) 산점도 - 임의로 점수 vs 학생 번호 (상관관계x)
plt.scatter(range(len(students_df)), students_df["math_score"])
plt.title("Scores by Student Index")
plt.xlabel("Student Index")
plt.ylabel("Score")
plt.show()