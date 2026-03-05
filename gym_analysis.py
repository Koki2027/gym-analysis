import pandas as pd
import matplotlib.pyplot as plt

# CSV読み込み
df = pd.read_csv("training_log.csv")

print("トレーニングデータ")
print(df)

# 最大重量
max_weight = df["weight"].max()
print("最大重量:", max_weight)

# トレーニング量
df["volume"] = df["weight"] * df["reps"] * df["sets"]

# 1RM推定
df["estimated_1rm"] = df["weight"] * (1 + df["reps"] / 30)

print("分析結果")
print(df)

# 種目ごとにグラフ作成
exercises = df["exercise"].unique()

for exercise in exercises:
    
    data = df[df["exercise"] == exercise]
    
    data["date"] = pd.to_datetime(data["date"])
    
    plt.figure()
    
    plt.plot(data["date"], data["weight"], marker="o")
    
    plt.title(f"{exercise} weight progress")
    plt.xlabel("Date")
    plt.ylabel("Weight")
    
    # グラフ保存
    filename = f"{exercise}_progress.png"
    plt.savefig(filename)
    
    print(f"グラフ保存: {filename}")

plt.show()