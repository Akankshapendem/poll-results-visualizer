import matplotlib.pyplot as plt
import seaborn as sns

def plot_learning_distribution(df):
    sns.countplot(x="Preferred_Learning", data=df)
    plt.title("Preferred Learning Method")
    plt.show()


def plot_satisfaction_vs_study(df):
    sns.boxplot(x="Satisfaction", y="Study_Hours", data=df)
    plt.title("Study Hours vs Satisfaction")
    plt.show()