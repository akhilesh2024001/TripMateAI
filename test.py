from tools.tavily_tool import tavily_search
# res=tavily_search("Best Hotel in india")
# print(res)
from tools.flight_tool import search_flights
res=search_flights("plan a 7 day plan to australia")
print(res)