import matplotlib.pyplot as plt

x=[1,2,3,4]
y=[2,4,6,8]

#1. plt.plot(x,y)
# plt.show()

#2. plt.scatter(x,y)
# plt.show()

# 3. plt.bar(x,y)
# plt.show()

# 4.plt.hist(x,y)
# plt.show()

# plt.pie(x,y)
# plt.show()

# plt.plot()
# plt.title('simpe line graph')
# plt.show()

# plt.plot(x,y)
# plt.title('simpe line graph')
# plt.xlabel('x axis')
# plt.ylabel('y axis')
# plt.show()

# CUSTOMIZING STYLE
# plt.plot(x,y)
# plt.title('simpe line graph')
# plt.xlabel('x axis')
# plt.ylabel('y axis')
# plt.plot(x,y,color='red',linestyle=':',marker='^') 
# plt.show()

# SAVEING PLOTS  image saved as plot.png
plt.plot(x,y)
plt.title('simpe line graph')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.plot(x,y,color='red',linestyle=':',marker='^')
plt.savefig('plot.png',dpi=300,bbox_inches='tight')
plt.show()

