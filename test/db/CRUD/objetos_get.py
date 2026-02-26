from fastapi import HTTPException
import database as db
from database import Router



@Router.get("/objetos")
async def get_objetos():
    async with db.pool.acquire() as conn:
        rows = await conn.fetch("""
            SELECT id, nombre, cantidad
            FROM public.objetos;
        """)

        # asyncpg devuelve Record → convertir a dict
        return [dict(row) for row in rows]


@Router.get("/objetos/{id}")
async def get_objeto_by_id(id: int):
    async with db.pool.acquire() as conn:
        row = await conn.fetchrow("""
            SELECT id, nombre, cantidad
            FROM public.objetos
            WHERE id = $1;
        """, id)

        if not row:
            raise HTTPException(status_code=404, detail="Objeto no encontrado")

        return dict(row)