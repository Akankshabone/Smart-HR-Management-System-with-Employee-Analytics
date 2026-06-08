import asyncio

def validate_name(name):
    if not name.isalpha():
        raise ValueError("Name must contain only alphabets")
    return name

def validate_salary(salary):
    try:
        return float(salary)
    except:
        raise ValueError("Invalid salary")

filter_high_salary = lambda employees: list(filter(lambda x: x[4] > 50000, employees))

async def fetch_data_async():
    print("Fetching data...")
    await asyncio.sleep(2)
    print("Data fetched!")
