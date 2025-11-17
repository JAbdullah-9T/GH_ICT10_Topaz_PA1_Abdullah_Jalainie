# DS2
from pyscript import display

glee = {'Clara', 'Jalainie', 'Nick',} # specifying sets
dance = {'Erich', 'Jade', 'Sasha'} # specifying sets

display(glee | dance, target='output') # union
display(glee.union(dance), target='output')

display(glee & dance, target='output') # intersection
display(glee.intersection(dance), target='output1')

display(glee - dance, target='output2') # difference
display(glee.difference(dance), target='output')

display(glee ^ dance, target='output3') # symmetric difference
display(glee.symmetric_difference(dance), 
target='output')

display(glee <= dance, target='output4') # subset
display(glee.issubset(dance), target='output')

display(glee >= dance, target='output5') # superset
display(glee.issuperset(dance), target='output')

display(type(glee), target = 'output')
display(glee, target = 'output')
display(type(dance), target = 'output')
display(dance, target = 'output')