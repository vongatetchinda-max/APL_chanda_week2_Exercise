daily_saving = 5000
total_saving = 0 
for day in range(1,6):
    total_saving += daily_saving
    print("Day", day,"Total saving:", total_saving, "KHR")

print("Final saving after 5 days:", total_saving, "KHR")