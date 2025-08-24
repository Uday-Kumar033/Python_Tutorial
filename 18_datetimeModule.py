# import datetime

# print(datetime.datetime.now())

from datetime import datetime, timedelta
print(datetime.now())
cur_date = datetime.now()
print(cur_date)
print(cur_date.year)
print(cur_date.month)
print(cur_date.hour)

formated_date = cur_date.strftime('%d/%m/%Y')
print(formated_date)

future_date = cur_date + timedelta(days= 10)
print(f'Future date {future_date}')