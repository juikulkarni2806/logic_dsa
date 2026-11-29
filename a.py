import asyncio
# async def hello():
#     print("Hello!")
#     await asyncio.sleep(2)
    

#     print("Welcome to Python")



# asyncio.run(hello()) 
async def num():
    for i in range(1,6):
        print(i)
        await asyncio.sleep(1)
asyncio.run(num()) 
