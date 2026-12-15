# #TODO 1:open weather_data.stock_data.json.
#
# # with open("weather_data.stock_data.json",mode = "r") as file:
# #     data = file.readlines()
# #     strip_weather_data = []
# #     for weather_data in data:
# #         strip_weather_data.append(weather_data.strip())
# #
# #     print(strip_weather_data)
# #
# # import stock_data.json
# # with open("weather_data.stock_data.json" ,mode = "r") as file:
# #     data = stock_data.json.reader(file)
# #     temperature = []
# #     for row in data:
# #         if row[1] == "temp":
# #             pass
# #         else:
# #             temperature.append(int(row[1]))
# #
# #     print(temperature)
# #  This is why pandas library was build .
# #Creation of Pandas :
# import pandas as pd
# df = pd.DataFrame(
#     {
#         "Name": [
#             "Braund, Mr. Owen Harris",
#             "Allen, Mr. William Henry",
#             "Bonnell, Miss Elizabeth",
#         ],
#         "Age": [22, 35, 58],
#         "Sex": ["male", "male", "female"],
#     }
# )
# # print(df)
#
# #Creation of Series:
# # ages = pd.Series([22, 35, 58], name="Age")
# # print(ages)
# import pandas as pd
# data = pd.read_csv("weather_data.stock_data.json")
# # print(data)
# # print(type(data))
#
# #Convert Column to a list .
# temp_list = data.temp.tolist()
# # print(temp_list)
# # Average of Temperature.
# average_temp = data.temp.mean()
# # print(average_temp)
#
# #Max temperature in df.
# max_temp = data["temp"].max()
# # print(max_temp)
#
# #Get data in columns .
# # print(data[data.day == "Monday"])
#
# # print(data[data.temp == data.temp.max()])
#
# #Convert Monday Temperature to Fahrenheit.
# # monday = data[data.day == "Monday"]
# # print(monday)
# # monday_temp = monday.temp
# # print(monday_temp)
# # fahrenheit = monday_temp * 9/5 + 32
# # print(fahrenheit)
#
# #Create a DataFrame from scratch.
#
# data_dic =     {
#         "Student":["Kashaf","Musa","Fardeen","mohan"],
#         "Score":[23,40,70,30],
#         "Age":[20,18,10,3]
#     }
# data = pd.DataFrame(data_dic)
# data.to_csv("new_data.stock_data.json")

import pandas as pd
data = pd.read_csv("squiral_data.csv")

grey_count = len(data[data["Primary Fur Color"] == "Gray"])
red_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
black_count = len(data[data["Primary Fur Color"] == "Black"])

fur_color_data = {
    "Fur Color": ["Grey", "Red", "Black"],
    "Count": [grey_count, red_count, black_count]
}

df = pd.DataFrame(fur_color_data)
df.to_csv("squiral_count.stock_data.json")
