import asyncio
async def hello():
    print("Hello!")
    await asyncio.sleep(2)
    

    print("Welcome to Python")

asyncio.run(hello()) 