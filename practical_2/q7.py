import datetime

def generate_dates():
    today = datetime.date.today()

    for i in range(7):
        yield today + datetime.timedelta(days=i)


# Display dates
for date in generate_dates():
    print(date)