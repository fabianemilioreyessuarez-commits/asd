from pydantic import EmailStr
from fastapi import HTTPException
import database as db
from database import Router

@Router.put("/objetos/{id}")
async def update_all_objeto(id: int, new_name: str, cantidad: int):
    async with db.pool.acquire() as conn:
        full_update = await conn.fetchrow(
            """
            UPDATE public.objetos
            SET nombre = $1,
            cantidad = $2
            WHERE id = $3
            RETURNING *;
            """, new_name, cantidad, id
        )

    if full_update is None:
        raise HTTPException(status_code=404, detail="Objeto no encontrado")
    
    return dict(full_update)

    

@Router.patch("/objetos_name/{id}")
async def update_objeto_name(id: int, new_name: str):
    async with db.pool.acquire() as conn:
        name_update = await conn.fetchrow(
            """
            UPDATE public.objetos
            SET nombre = $1
            WHERE id = $2
            RETURNING id, nombre;
            """, new_name, id
        )

    if name_update is None:
        raise HTTPException(status_code=404, detail="Objeto no encontrado")
    
    return dict(name_update)
################################################
@Router.patch("/objetos_cantidad/{id}")
async def update_objeto_cantidad(id: int, new_cantidad: int):
    async with db.pool.acquire() as conn:
        cantidad_update = await conn.fetchrow(
            """
            UPDATE public.objetos
            SET cantidad = $1
            WHERE id = $2
            RETURNING id, nombre, cantidad;
            """, new_cantidad, id
        )

    if cantidad_update is None:
        raise HTTPException(status_code=404, detail="Objeto no encontrado")
    
    return dict(cantidad_update)
