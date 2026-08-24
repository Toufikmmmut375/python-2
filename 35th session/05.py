# THROUGH zip() we can zip more than two iterables

fighters = ["khabib" , "islam", "umar", "usman"]
techniques = ["wrestler" , "taikondo" , "muray thai" , "striker"]
heights = ["5'10\"", "5'11\"", "5'9\"", "5'10\""]

specification = list(zip(fighters,techniques,heights))

for fighter , technique , height in specification:
    print(f"{fighter} is a {height} {technique}")
