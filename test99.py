# import collections

# string = 'abba'
# #to_list = list(string)
# counts = {}

# for item in string:
#     if item in counts:
#         counts[item] += 1
#     else:
#         counts[item] = 1

# print(counts)
import re
strg = '11052426754451988726686811688705876___e_mjlNbctAvV_tA_wU.8M2.-5i6xG4-57RSe94ve7W58081rr9'
s = re.search(r"_(.+?\.\w+)", strg)
print(s.group(1))