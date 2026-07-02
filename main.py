import matplotlib.pyplot as plt


days=['Mon','Tue','Wed','Thu','Fri']
scores=[70,85,60,90,75]


plt.plot(days,scores)
plt.show()


plt.plot(days, scores)
plt.title('My Quize Score tracker')
plt.xlabel('Day of the Week')
plt.ylabel('Score')
plt.grid(True)
plt.ylim(0,100)
plt.show()


plt.plot(days,scores,color='green',marker='D',linestyle='dotted',linewidth=2)
plt.title('My Quiz Score tracker')
plt.xlabel('day of the week')
plt.ylabel('score')
plt.grid(True)
plt.ylim(0,100)
plt.show()


plt.bar(days,scores,color='orange')
plt.title('My Quiz Score Bar Chart')
plt.xlabel('day of the week')
plt.ylabel('score')
plt.ylim(0,100)
plt.show()