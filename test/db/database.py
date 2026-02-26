import asyncpg
from fastapi import APIRouter

SENA_HOST = "aws-0-us-west-2.pooler.supabase.com"
SENA_USER = "postgres.vcfbzwteaodlznqppqyq"
SENA_PWD = "DWzaWsmg7dxSxMKy"
Router = APIRouter()


DB_CONFIG = {
    "host": "aws-1-us-east-2.pooler.supabase.com",
    "port": 6543,
    "database": "postgres",
    "user": "postgres.tzlenppmdcauhhspyavk",
    "password": "c4ll_0f_th3_v01d",
    "ssl": "require",
}

pool: asyncpg.Pool | None = None


async def startup():
    global pool
    pool = await asyncpg.create_pool(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        database=DB_CONFIG["database"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        ssl=DB_CONFIG["ssl"],
        min_size=1,
        max_size=5,
        statement_cache_size=0
    )


async def shutdown():
    global pool
    if pool:
        await pool.close()

