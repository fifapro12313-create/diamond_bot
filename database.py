from motor.motor_asyncio import AsyncIOMotorClient
import os

class Database:
    def __init__(self, mongo_url):
        self.client = AsyncIOMotorClient(mongo_url)
        self.db = self.client["diamond_bot"]
        self.users = self.db["users"]

    async def get_user(self, user_id):
        user = await self.users.find_one({"_id": user_id})
        if not user:
            user = {"_id": user_id, "balance": 0, "rep": 0, "last_daily": 0}
            await self.users.insert_one(user)
        return user

    async def add_balance(self, user_id, amount):
        await self.users.update_one({"_id": user_id}, {"$inc": {"balance": amount}}, upsert=True)

    async def add_rep(self, user_id):
        await self.users.update_one({"_id": user_id}, {"$inc": {"rep": 1}}, upsert=True)

    async def set_daily(self, user_id, timestamp):
        await self.users.update_one({"_id": user_id}, {"$set": {"last_daily": timestamp}}, upsert=True)