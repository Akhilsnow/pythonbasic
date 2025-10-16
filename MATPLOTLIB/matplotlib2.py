                                                 # pandas in matpoltlib
# output-saved as pandas in matplotlib fig1.png

# import pandas as pd
# import matplotlib.pyplot as plt

'''data={
    'month':['jan','feb','mar','apr','may','jun'],
    'sales':[250,300,280,500,700,650],
    'expenses':[200,220,250,400,450,500]
}
df=pd.DataFrame(data)
df.plot(x='month',y='sales')
plt.show()'''

# MULTIPLE COLUMNS
'''data={
    'month':['jan','feb','mar','apr','may','jun'],
    'sales':[250,300,280,500,700,650],
    'expenses':[200,220,250,400,450,500]
}
df=pd.DataFrame(data)
df.plot(x='month',y=['sales','expenses'])
plt.show()'''


                                                    # drawing a pie chart

import matplotlib.pyplot as plt

sizes=[40,25,20,15]
labels=['apples','bananas','cherries','dates']

plt.pie(sizes,labels=labels,autopct='%1.1f%%')
plt.show()
