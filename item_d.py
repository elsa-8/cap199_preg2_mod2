# Solucion
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Boxplots de variables numéricas', fontsize=16, fontweight='bold')

# Boxplot de age
axes[0].boxplot(df['age'], patch_artist=True,
                boxprops=dict(facecolor='lightblue'))
axes[0].set_title('Age')
axes[0].set_ylabel('Valor')

# Boxplot de bmi
axes[1].boxplot(df['bmi'], patch_artist=True,
                boxprops=dict(facecolor='lightgreen'))
axes[1].set_title('BMI')

# Boxplot de cholesterol_level
axes[2].boxplot(df['cholesterol_level'], patch_artist=True,
                boxprops=dict(facecolor='lightcoral'))
axes[2].set_title('Cholesterol Level')

plt.tight_layout(rect=[0, 0, 1, 0.93])
plt.show()
