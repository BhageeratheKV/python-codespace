import matplotlib.pyplot as plt
grades = ['A', 'B', 'C', 'D']
distribution = [30, 45, 15, 10]
plt.pie(distribution, lables=grades, autopct= '%1.1f%%' , startangle=90, colors=['gold', 'lightblue', 'lightgreen', 'orange'])
plt.title('grade distribution in the class', fontsize=14)
plt.show()